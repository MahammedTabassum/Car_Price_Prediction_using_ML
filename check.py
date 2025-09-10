import pandas as pd

# Load train and test datasets
train_df = pd.read_csv("dataset\\train-data.csv")
test_df = pd.read_csv("dataset\\test-data.csv")

# Display the first five rows
print(train_df.head())

# Check dataset info
print(train_df.info())

# Check for missing values
print(train_df.isnull().sum())

print(df.columns)
