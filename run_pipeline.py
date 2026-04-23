import subprocess

def run_etl():
    print("🚀 Starting Batch ETL Pipeline...")

    try:
        result = subprocess.run(
            ["python", "-m", "src.etl.spark_job"],
            check=True
        )

        print("✅ Pipeline completed successfully!")

    except subprocess.CalledProcessError as e:
        print("❌ Pipeline failed!")
        print(e)

if __name__ == "__main__":
    run_etl()