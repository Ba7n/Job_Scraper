import pandas as pd
import os

# -------------------------------
# Step 1: Load Data
# -------------------------------
file_path = "D:/pharma-sales-analysis/data/raw/salesdaily.csv"
df = pd.read_csv(file_path)

df_clean = df.copy()

# -------------------------------
# Step 2: Convert Date
# -------------------------------
df_clean['datum'] = pd.to_datetime(df_clean['datum'], errors='coerce')

invalid_dates = df_clean['datum'].isnull().sum()
print(f"Invalid date entries: {invalid_dates}")

# -------------------------------
# Step 3: Drop Invalid Columns
# -------------------------------
if 'Hour' in df_clean.columns:
    df_clean = df_clean.drop(columns=['Hour'])

# -------------------------------
# Step 4: Clean Text Columns
# -------------------------------
df_clean['Weekday Name'] = df_clean['Weekday Name'].str.strip()

# -------------------------------
# Step 5: Create Time Features
# -------------------------------
df_clean['Year'] = df_clean['datum'].dt.year
df_clean['Month'] = df_clean['datum'].dt.month
df_clean['Month_Name'] = df_clean['datum'].dt.month_name()

# -------------------------------
# Step 6: Reshape Data
# -------------------------------
df_long = df_clean.melt(
    id_vars=['datum', 'Year', 'Month', 'Month_Name', 'Weekday Name'],
    var_name='Drug_Category',
    value_name='Sales'
)

# -------------------------------
# Step 7: Validation
# -------------------------------
negative_count = (df_long['Sales'] < 0).sum()
print(f"Negative values found: {negative_count}")

print("Null values summary:")
print(df_long.isnull().sum())

# -------------------------------
# Step 8: Save Clean Data
# -------------------------------
output_path = "D:\pharma-sales-analysis\data\processed"
os.makedirs(output_path, exist_ok=True)

output_file = os.path.join(output_path, 'cleaned_sales.csv')
df_long.to_csv(output_file, index=False)

print(f"✅ Cleaned data saved to {output_file}")