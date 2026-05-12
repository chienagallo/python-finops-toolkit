import pandas as pd

def summarize_csv(filepath: str) -> None:
    """Read a billing CSV and print basic cost summary."""
    df = pd.read_csv(filepath)
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())

if __name__ == "__main__":
    print("Script ready. Pass a CSV path to summarize_csv().")
