import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from catboost import CatBoostRegressor

# Load dataset
df = pd.read_csv("dataset\\train-data.csv")

# Drop unnecessary columns
df.drop(columns=['Unnamed: 0', 'New_Price'], inplace=True)

# Handle missing values and convert columns
df['Mileage'] = df['Mileage'].str.replace(" kmpl", "").str.replace(" km/kg", "").astype(float)
df['Engine'] = df['Engine'].str.replace(" CC", "").astype(float)
df['Power'] = df['Power'].str.replace(" bhp", "").replace("null", None).astype(float)

df.fillna({
    'Mileage': df['Mileage'].median(),
    'Engine': df['Engine'].median(),
    'Power': df['Power'].median(),
    'Seats': df['Seats'].mode()[0]
}, inplace=True)

# Feature Engineering
df['Car_Age'] = 2025 - df['Year']  # Calculate car age
df.drop(columns=['Year'], inplace=True)  # Drop original year column

# Extract Brand from Name
df['Brand'] = df['Name'].str.split().str[0]
df.drop(columns=['Name'], inplace=True)

# Define categorical and numerical columns
categorical_cols = ['Fuel_Type', 'Transmission', 'Owner_Type', 'Location', 'Brand']
numerical_cols = [col for col in df.columns if col not in categorical_cols + ['Price']]

# One-Hot Encoding for categorical variables
ohe = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
encoded_categorical = ohe.fit_transform(df[categorical_cols])
encoded_df = pd.DataFrame(encoded_categorical, columns=ohe.get_feature_names_out(categorical_cols))

# Scale Numerical Features
scaler = StandardScaler()
scaled_numerical = scaler.fit_transform(df[numerical_cols])
scaled_df = pd.DataFrame(scaled_numerical, columns=numerical_cols)

# Combine features
X = pd.concat([scaled_df, encoded_df], axis=1)
y = np.log1p(df['Price'])  # Apply log transformation

# Remove outliers (Prices beyond 99th percentile)
upper_limit = np.percentile(y, 99)
lower_limit = np.percentile(y, 1)
y = np.clip(y, lower_limit, upper_limit)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define models
models = {
    "XGBoost": XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, random_state=42),
    "LightGBM": LGBMRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, random_state=42),
    "CatBoost": CatBoostRegressor(n_estimators=500, learning_rate=0.05, depth=6, verbose=0, random_state=42)
}

# Train and evaluate models
best_model, best_score = None, float("-inf")

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    y_pred = np.expm1(y_pred)  # Convert log-transformed predictions back
    y_test_original = np.expm1(y_test)
    
    score = r2_score(y_test_original, y_pred)
    print(f"\n{name} Model Performance:")
    print("MAE:", mean_absolute_error(y_test_original, y_pred))
    print("MSE:", mean_squared_error(y_test_original, y_pred))
    print("R2 Score:", score)

    # Save the best model
    if score > best_score:
        best_model, best_score = model, score

# Save the best model and encoders
joblib.dump(best_model, "car_price_model.pkl")
joblib.dump(ohe, "encoder.pkl")
joblib.dump(scaler, "scaler.pkl")
print("\nBest model and encoders saved successfully!")
