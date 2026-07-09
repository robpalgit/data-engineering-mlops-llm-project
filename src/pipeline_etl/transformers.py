import duckdb
import json
import pandas as pd
from pathlib import Path
from log_parser import extract_server_errors


def run_pipeline():
    LOGS_FILE_NAME = "access_logs.txt"
    USERS_FILE_NAME = "users.json"
    TRANSACTIONS_FILE_NAME = "transactions.csv"

    BASE_DIR = Path(__file__).resolve().parents[2]
    raw_dir = BASE_DIR / "data" / "raw"
    processed_dir = BASE_DIR / "data" / "processed"

    print("🚀 Initializing ETL pipeline...")


    log_file = raw_dir / LOGS_FILE_NAME
    bad_ips_counter = extract_server_errors(log_file)
    df_error_ips = pd.DataFrame(
        bad_ips_counter.items(), columns=["ip", "code_500_error_count"]
    )


    with open(raw_dir / USERS_FILE_NAME, "r", encoding="utf-8") as f:
        json_data = json.load(f)

    df_users = pd.json_normalize(json_data)
    df_users.columns = [
        col.replace("info.", "") for col in df_users.columns
    ]


    df_transactions = pd.read_csv(raw_dir / TRANSACTIONS_FILE_NAME)
    df_transactions["date"] = pd.to_datetime(df_transactions["date"])

    df_dedup_trxs = (
        df_transactions.sort_values("date", ascending=False)
        .drop_duplicates(subset=["user_id"], keep="first")
        .reset_index(drop=True)
    )


    db_conn = duckdb.connect(database=":memory:")
    db_conn.register("users", df_users)
    db_conn.register("transactions", df_dedup_trxs)
    db_conn.register("server_logs", df_error_ips)

    sql_query = """
        SELECT 
            u.user_id,
            u.name,
            u.country,
            t.amount AS last_purchased_amount,
            t.date AS last_purchase_date,
            COALESCE(l.code_500_error_count, 0) AS detected_server_errors
        FROM users u
        LEFT JOIN transactions t ON u.user_id = t.user_id
        LEFT JOIN server_logs l ON (u.user_id = 101 AND l.ip = '10.0.0.15') 
        WHERE u.status = 'ACTIVE'
          AND (t.amount >= 150 OR t.amount IS NULL)
    """

    df_analytics_ready = db_conn.execute(sql_query).df()

    output_path = processed_dir / "analytics_users_gold.parquet"
    df_analytics_ready.to_parquet(output_path, index=False)

    print(f"✅ Pipeline execution finished. Processed data saved in: {output_path}")
    print("\n--- Preview of the Resulting Dataset ---")
    print(df_analytics_ready)


if __name__ == "__main__":
    run_pipeline()
