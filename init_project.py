import os
from pathlib import Path


def create_project_structure():
    root = Path(".")

    folders = [
        root / ".github" / "workflows",
        root / "config",
        root / "data" / "raw",
        root / "data" / "processed",
        root / "data" / "vector_store",
        root / "deployments" / "azure-df-templates",
        root / "deployments" / "manifests",
        root / "src" / "pipeline_etl",
        root / "src" / "ml_models",
        root / "src" / "llm_rag",
        root / "src" / "api",
        root / "triggers_csharp" / "BlobTriggerFunction",
        root / "tests",
    ]

    files = {
        root / ".github" / "workflows" / "ci-cd.yml": "# CI/CD Pipeline",
        root / "config" / "settings.yaml": "# Global configurations",
        root / "src" / "__init__.py": "",
        root / "src" / "pipeline_etl" / "__init__.py": "",
        root / "src" / "pipeline_etl" / "log_parser.py": "",
        root / "src" / "pipeline_etl" / "transformers.py": "",
        root / "src" / "pipeline_etl" / "utils.py": "",
        root / "src" / "ml_models" / "__init__.py": "",
        root / "src" / "ml_models" / "train.py": "",
        root / "src" / "ml_models" / "predict.py": "",
        root / "src" / "llm_rag" / "__init__.py": "",
        root / "src" / "llm_rag" / "embedder.py": "",
        root / "src" / "llm_rag" / "rag_chain.py": "",
        root / "src" / "api" / "__init__.py": "",
        root / "src" / "api" / "main.py": "",
        root / "src" / "api" / "routes.py": "",
        root
        / "triggers_csharp"
        / "BlobTriggerFunction"
        / "BlobTrigger.cs": "// C# code",
        root / "tests" / "test_pipeline.py": "",
        root / "tests" / "test_ml.py": "",
        root / "tests" / "test_api.py": "",
        root / ".dockerignore": "__pycache__/\n*.pyc\ndata/\n.env",
        root / ".gitignore": "__pycache__/\n*.pyc\ndata/\n.env\n.vscode/",
        root / "Dockerfile.api": "FROM python:3.11-slim",
        root / "Dockerfile.pipeline": "FROM python:3.11-slim",
        root / "docker-compose.yml": "version: '3.8'\nservices:",
        root / "requirements.txt": "pandas\nduckdb\nfastapi\nlangchain",
        root
        / "README.md": "# My first Data/ML/MLOps Engineering project \n",
    }

    print("🚀 Initializing the automated creation of project structure...")

    # Folders creation
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
        print(f"📁 Created or already existent folder: {folder}")

    # Files creation
    for file_path, file_content in files.items():
        if not file_path.exists():
            file_path.write_text(file_content, encoding="utf-8")
            print(f"📄 File created: {file_path}")
        else:
            print(f"⚠️ File already exists, omitted: {file_path}")

    # Automated creation of .gitkeep files for empty or destination-only folders
    print("\n🔍 Checking for folders that need a .gitkeep file...")
    non_empty_folders = {p.parent for p in files.keys()}

    for folder in folders:
        if folder not in non_empty_folders:
            gitkeep_path = folder / ".gitkeep"
            if not gitkeep_path.exists():
                gitkeep_path.write_text(
                    "# Placeholder to track empty directory in Git\n",
                    encoding="utf-8",
                )
                print(f"📌 Added .gitkeep to: {folder}")

    print(
        "\n✅ Project folder structure successfully generated with Git tracking!"
    )


if __name__ == "__main__":
    create_project_structure()
