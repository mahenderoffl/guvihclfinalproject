import pandas as pd

def load_csv_files(filepaths):
    dfs = [pd.read_csv(fp) for fp in filepaths]
    return dfs

def merge_and_clean_data(dfs):
    # Merge all dataframes
    df = pd.concat(dfs, ignore_index=True)
    # Standardize date format
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    # Remove duplicates
    df = df.drop_duplicates()
    # Handle missing values
    df = df.fillna(method='ffill').fillna(method='bfill')
    # Filter invalid values (e.g., negative temperatures)
    df = df[df['Temp'] >= -50]
    return df

def export_cleaned_data(df, output_path):
    df.to_csv(output_path, index=False)
