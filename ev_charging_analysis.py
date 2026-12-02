import pandas as pd

# Load the EV charging dataset
df = pd.read_csv(
    "ev_charging_dataset.csv",
    encoding="latin1",
    sep=",",
    engine="python",
    on_bad_lines="warn"
)

# Display first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head().to_string())

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Display dataset size
print("\nDATASET SHAPE:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Display missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())