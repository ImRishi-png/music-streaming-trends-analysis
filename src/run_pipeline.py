from clean_data import clean_dataset
from analyze_trends import run_analysis
from plot_charts import generate_charts

def main():
    print("1/3 Cleaning dataset...")
    clean_dataset()
    print("2/3 Running SQLite analytical queries...")
    run_analysis()
    print("3/3 Generating charts...")
    generate_charts()
    print("\nPipeline complete.")

if __name__ == "__main__":
    main()
