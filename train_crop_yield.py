import os
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# =========================
# 1. Paths
# =========================
DATA_PATH = "data/crop_yield.csv"
RESULTS_DIR = "results"
MODELS_DIR = "models"

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)

# =========================
# 2. Load dataset
# =========================
print("Loading dataset...")
df = pd.read_csv(DATA_PATH)

print("\nDataset loaded successfully.")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

# =========================
# 3. Define target and features
# =========================
target_col = "Yield"

if target_col not in df.columns:
    raise ValueError(f"Target column '{target_col}' not found in dataset.")

# Drop rows where target is missing
df = df.dropna(subset=[target_col]).copy()

# IMPORTANT:
# 'Production' is strongly linked with Yield and can cause leakage
# because Yield is often derived from Production and Area.
# So we drop it for a more honest model.
drop_cols = ["Yield", "Production"]

X = df.drop(columns=drop_cols, errors="ignore")
y = df[target_col]

print("\nFeatures being used:")
print(X.columns.tolist())

# =========================
# 4. Separate numeric and categorical columns
# =========================
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()
numeric_cols = X.select_dtypes(exclude=["object"]).columns.tolist()

print("\nCategorical columns:", categorical_cols)
print("Numeric columns:", numeric_cols)

# =========================
# 5. Preprocessing
# =========================
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_cols),
    ("cat", categorical_transformer, categorical_cols)
])

# =========================
# 6. Model pipeline
# =========================
model = RandomForestRegressor(
    n_estimators=120,
    max_depth=18,
    random_state=42,
    n_jobs=-1
)

pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", model)
])

# =========================
# 7. Train-test split
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("\nTrain shape:", X_train.shape)
print("Test shape:", X_test.shape)

# =========================
# 8. Train model
# =========================
print("\nTraining regression model...")
pipeline.fit(X_train, y_train)

# =========================
# 9. Predict
# =========================
y_pred = pipeline.predict(X_test)

# =========================
# 10. Evaluation
# =========================
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nModel Performance:")
print(f"MAE  : {mae:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R2   : {r2:.4f}")

with open(os.path.join(RESULTS_DIR, "regression_report.txt"), "w", encoding="utf-8") as f:
    f.write("Crop Yield Prediction Report\n")
    f.write("============================\n\n")
    f.write(f"MAE  : {mae:.4f}\n")
    f.write(f"RMSE : {rmse:.4f}\n")
    f.write(f"R2   : {r2:.4f}\n")

# =========================
# 11. Demo predictions
# =========================
comparison_df = X_test.head(10).copy()
comparison_df["Actual_Yield"] = y_test.head(10).values
comparison_df["Predicted_Yield"] = y_pred[:10]

print("\nSample Predictions:")
print(comparison_df[["Actual_Yield", "Predicted_Yield"]])

comparison_df.to_csv(os.path.join(RESULTS_DIR, "sample_predictions.csv"), index=False)

# =========================
# 12. Plot actual vs predicted
# =========================
plt.figure(figsize=(7, 7))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.xlabel("Actual Yield")
plt.ylabel("Predicted Yield")
plt.title("Actual vs Predicted Crop Yield")

min_val = min(y_test.min(), y_pred.min())
max_val = max(y_test.max(), y_pred.max())
plt.plot([min_val, max_val], [min_val, max_val], linestyle="--")

plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "actual_vs_predicted.png"), dpi=300)
plt.show()

# =========================
# 13. Farmer recommendation insights
# =========================
insights = []

avg_yield_by_crop = df.groupby("Crop")["Yield"].mean().sort_values(ascending=False)
top_5_crops = avg_yield_by_crop.head(5)

insights.append("Top 5 crops by average yield:")
for crop, val in top_5_crops.items():
    insights.append(f"- {crop}: {val:.3f}")

avg_yield_by_state = df.groupby("State")["Yield"].mean().sort_values(ascending=False)
top_5_states = avg_yield_by_state.head(5)

insights.append("\nTop 5 states by average yield:")
for state, val in top_5_states.items():
    insights.append(f"- {state}: {val:.3f}")

avg_yield_by_season = df.groupby("Season")["Yield"].mean().sort_values(ascending=False)
insights.append("\nAverage yield by season:")
for season, val in avg_yield_by_season.items():
    insights.append(f"- {season}: {val:.3f}")

with open(os.path.join(RESULTS_DIR, "farmer_recommendation_insights.txt"), "w", encoding="utf-8") as f:
    f.write("Farmer Recommendation Insights\n")
    f.write("==============================\n\n")
    f.write("\n".join(insights))

print("\nFarmer Recommendation Insights:")
print("\n".join(insights))

# =========================
# 14. Save model
# =========================
joblib.dump(pipeline, os.path.join(MODELS_DIR, "crop_yield_model.pkl"))

print("\nSaved files:")
print("- results/regression_report.txt")
print("- results/sample_predictions.csv")
print("- results/actual_vs_predicted.png")
print("- results/farmer_recommendation_insights.txt")
print("- models/crop_yield_model.pkl")