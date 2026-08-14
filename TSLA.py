import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("TSLA_messy.csv")

# Display the first 5 rows
df.head()
import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------


print("Initial shape:", df.shape)

# Initial inspection
print(df.head())
print(df.info())
print(df.dtypes)
print(df.describe())


# --------------------------------------------------
# 2. CONVERT DATE
# --------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove records where Date is invalid/missing
df = df.dropna(subset=["Date"])


# --------------------------------------------------
# 3. CONVERT NUMERICAL COLUMNS
# --------------------------------------------------

numeric_columns = ["Open", "High", "Low", "Close", "Volume"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")


# --------------------------------------------------
# 4. CHECK MISSING VALUES
# --------------------------------------------------

print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Remove records missing essential numerical information
df = df.dropna(subset=numeric_columns)


# --------------------------------------------------
# 5. REMOVE DUPLICATES
# --------------------------------------------------

print("\nDuplicates before cleaning:", df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicates after cleaning:", df.duplicated().sum())


# --------------------------------------------------
# 6. SORT CHRONOLOGICALLY
# --------------------------------------------------

df = df.sort_values("Date")
df = df.reset_index(drop=True)


# --------------------------------------------------
# 7. VALIDATE NUMERICAL VALUES
# --------------------------------------------------

invalid_prices = (
    (df["Open"] <= 0) |
    (df["High"] <= 0) |
    (df["Low"] <= 0) |
    (df["Close"] <= 0) |
    (df["Volume"] < 0) |
    (df["High"] < df["Low"]) |
    (df["High"] < df["Open"]) |
    (df["High"] < df["Close"]) |
    (df["Low"] > df["Open"]) |
    (df["Low"] > df["Close"])
)

print("\nInvalid records:", invalid_prices.sum())

# Remove only records that violate financial-data constraints
df = df[~invalid_prices].copy()


# --------------------------------------------------
# 8. REMOVE REDUNDANT COLUMN IF PRESENT
# --------------------------------------------------

df = df.drop(columns=["Adj Close"], errors="ignore")


# --------------------------------------------------
# 9. CREATE NEW FEATURES
# --------------------------------------------------

df["Year"] = df["Date"].dt.year

df["Price_Range"] = df["High"] - df["Low"]


# --------------------------------------------------
# 10. FINAL VALIDATION
# --------------------------------------------------

print("\nFinal shape:", df.shape)

print("\nFinal info:")
df.info()

print("\nFinal missing values:")
print(df.isnull().sum())

print("\nFinal duplicate count:")
print(df.duplicated().sum())

print("\nFinal descriptive statistics:")
print(df.describe())

print("\nDates sorted:", df["Date"].is_monotonic_increasing)


# --------------------------------------------------
# 11. SAVE CLEAN DATASET
# --------------------------------------------------

df.to_csv("TSLA_cleaned.csv", index=False)

print("\nCleaned dataset saved as TSLA_cleaned.csv")