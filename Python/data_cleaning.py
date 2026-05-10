import pandas as pd

# ==============================
# LOAD DATASET
# ==============================

df = pd.read_excel(r"C:\Users\Praneeth Kaleswaram\Downloads\resume_project\Data\Raw\Online Retail.xlsx")

print("Dataset Loaded Successfully")
print("Original Shape:", df.shape)

# ==============================
# DATA CLEANING
# ==============================

# Remove missing Customer IDs
df = df.dropna(subset=['CustomerID'])

# Remove cancelled/returned orders
df = df[df['Quantity'] > 0]

# Remove negative or zero prices
df = df[df['UnitPrice'] > 0]

# Remove duplicates
df = df.drop_duplicates()

# ==============================
# FEATURE ENGINEERING
# ==============================

# Create Revenue column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# ==============================
# OUTPUT INFORMATION
# ==============================

print("\nData Cleaning Completed")
print("Cleaned Shape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nSample Data:")
print(df.head())

# ==============================
# SAVE CLEANED DATA
# ==============================

output_path = r"C:\Users\Praneeth Kaleswaram\Downloads\resume_project\Data\Processed\cleaned_retail.csv"

df.to_csv(output_path, index=False)

print(f"\nCleaned dataset saved to:\n{output_path}")