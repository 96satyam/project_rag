import os

# Define the folder structure
project_structure = {
    "config": [
        "database_config.py",
        "model_config.py",
        "embedding_config.py",
        "app_config.py"
    ],
    "src": {
        "data_ingestion": {
            "files": ["__init__.py", "project_scanner.py", "file_analyzer.py", "metadata_extractor.py"],
            "language_parsers": [
                "__init__.py",
                "javascript_parser.py",
                "python_parser.py",
                "java_parser.py",
                "typescript_parser.py",
                "base_parser.py"
            ]
        },
        "documentation_generation": {
            "files": ["__init__.py", "project_documenter.py", "file_documenter.py",
                      "function_documenter.py", "pattern_recognizer.py"],
            "doc_templates": [
                "project_template.py", "file_template.py", "function_template.py"
            ]
        },
        "preprocessing": [
            "__init__.py", "hierarchical_processor.py", "chunk_generator.py",
            "context_enricher.py", "relationship_mapper.py", "metadata_processor.py"
        ],
        "embedding": [
            "__init__.py", "embedding_manager.py", "code_embedder.py",
            "text_embedder.py", "hybrid_embedder.py", "embedding_cache.py"
        ],
        "storage": [
            "__init__.py", "mongo_client.py", "document_models.py",
            "chunk_repository.py", "project_repository.py", "embedding_repository.py"
        ],
        "retrieval": [
            "__init__.py", "query_processor.py", "semantic_retriever.py",
            "code_retriever.py", "hybrid_retriever.py", "reranker.py", "retrieval_pipeline.py"
        ],
        "generation": [
            "__init__.py", "response_generator.py", "prompt_manager.py",
            "context_assembler.py", "answer_validator.py", "response_formatter.py"
        ],
        "evaluation": [
            "__init__.py", "test_data_generator.py", "accuracy_evaluator.py",
            "retrieval_evaluator.py", "generation_evaluator.py", "benchmark_runner.py"
        ],
        "api": {
            "files": ["__init__.py", "main.py"],
            "endpoints": [
                "__init__.py", "query_endpoint.py", "admin_endpoints.py", "health_endpoints.py"
            ],
            "middleware": [
                "__init__.py", "auth_middleware.py", "logging_middleware.py"
            ],
            "schemas": [
                "__init__.py", "query_schemas.py", "response_schemas.py"
            ]
        },
        "utils": [
            "__init__.py", "file_utils.py", "text_utils.py",
            "code_utils.py", "logging_utils.py", "validation_utils.py"
        ]
    },
    "scripts": [
        "setup_database.py", "ingest_portfolio.py", "generate_embeddings.py",
        "run_evaluation.py", "update_documentation.py", "deploy_system.py"
    ],
    "tests": {
        "unit": [
            "test_parsers.py", "test_documenters.py", "test_chunking.py",
            "test_embedding.py", "test_retrieval.py", "test_generation.py"
        ],
        "integration": [
            "test_pipeline.py", "test_api.py", "test_database.py"
        ],
        "evaluation": {
            "test_datasets": [],
            "ground_truth": [],
            "benchmark_results": []
        }
    },
    "data": {
        "raw_projects": [],
        "processed_docs": [],
        "test_data": [],
        "embeddings_cache": []
    },
    "logs": {
        "ingestion": [],
        "processing": [],
        "api": []
    },
    "docker": [
        "Dockerfile", "docker-compose.yml", "requirements.txt"
    ],
    "docs": [
        "setup_guide.md", "api_documentation.md",
        "architecture_overview.md", "deployment_guide.md"
    ]
}


def create_structure(base_path, structure):
    """ Recursively create directories and files """
    if isinstance(structure, dict):
        for folder, content in structure.items():
            folder_path = os.path.join(base_path, folder)
            os.makedirs(folder_path, exist_ok=True)
            create_structure(folder_path, content)
    elif isinstance(structure, list):
        for item in structure:
            item_path = os.path.join(base_path, item)
            if "." in item:  # It's a file
                open(item_path, "w").close()
            else:  # It's a folder
                os.makedirs(item_path, exist_ok=True)


if __name__ == "__main__":
    base_dir = "code-portfolio-rag"
    os.makedirs(base_dir, exist_ok=True)
    create_structure(base_dir, project_structure)
    print(f"✅ Project structure created under '{base_dir}/'")
