from src.integration.pipeline import run_pipeline

if __name__ == "__main__":
    print(run_pipeline().to_string(index=False))
