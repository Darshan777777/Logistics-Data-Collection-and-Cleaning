
from pathlib import Path
import pandas as pd
import numpy as np

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)
VISUAL_DIR.mkdir(exist_ok=True)

# Load hourly demand data
df = pd.read_csv(
    DATA_DIR / "hourly_demand.csv",
    parse_dates=["pickup_hour_datetime"]
)

df = df.sort_values("pickup_hour_datetime").reset_index(drop=True)

print("=" * 65)
print("WEEK 6 - PREDICTIVE MODELING")
print("=" * 65)

print("\nOriginal hourly records:", len(df))

# Target variable
df["Demand"] = df["Requested_Trips"]

# Calendar features
df["Hour"] = df["pickup_hour_datetime"].dt.hour
df["Day_Of_Week_Number"] = (
    df["pickup_hour_datetime"].dt.day_of_week
)
df["Day_Of_Month"] = df["pickup_hour_datetime"].dt.day
df["Is_Weekend"] = (
    df["Day_Of_Week_Number"] >= 5
).astype(int)

# Historical demand features
df["Lag_1"] = df["Demand"].shift(1)
df["Lag_24"] = df["Demand"].shift(24)
df["Lag_168"] = df["Demand"].shift(168)

# Rolling average using past observations only
df["Rolling_Mean_24"] = (
    df["Demand"].shift(1).rolling(window=24).mean()
)

# Remove rows without sufficient historical data
df = df.dropna().reset_index(drop=True)

print("\nFeature engineering completed.")
print("Records after lag creation:", len(df))

print("\nFeatures:")
print([
    "Hour",
    "Day_Of_Week_Number",
    "Day_Of_Month",
    "Is_Weekend",
    "Lag_1",
    "Lag_24",
    "Lag_168",
    "Rolling_Mean_24"
])

print("\nTarget: Demand")

print("\nFeature engineering completed successfully!")

# --------------------------------------------------
# CHRONOLOGICAL TRAIN-TEST SPLIT
# --------------------------------------------------

features = [
    "Hour",
    "Day_Of_Week_Number",
    "Day_Of_Month",
    "Is_Weekend",
    "Lag_1",
    "Lag_24",
    "Lag_168",
    "Rolling_Mean_24"
]

X = df[features]
y = df["Demand"]

split_index = int(len(df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("\nCHRONOLOGICAL TRAIN-TEST SPLIT")
print("-" * 65)

print("Training observations:", len(X_train))
print("Testing observations:", len(X_test))

print(
    "Training period:",
    df["pickup_hour_datetime"].iloc[0],
    "to",
    df["pickup_hour_datetime"].iloc[split_index - 1]
)

print(
    "Testing period:",
    df["pickup_hour_datetime"].iloc[split_index],
    "to",
    df["pickup_hour_datetime"].iloc[-1]
)

print("\nTrain-test split completed successfully!")

# --------------------------------------------------
# TRAIN MACHINE LEARNING MODELS
# --------------------------------------------------

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        max_depth=12,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=200,
        max_depth=15,
        min_samples_split=5,
        random_state=42,
        n_jobs=-1
    )
}

trained_models = {}

print("\nMODEL TRAINING")
print("-" * 65)

for name, model in models.items():

    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    trained_models[name] = model

    print(f"{name} trained successfully!")

print("\nAll three models trained successfully!")

# --------------------------------------------------
# MODEL PERFORMANCE EVALUATION
# --------------------------------------------------

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

results = []
predictions = {}

print("\nMODEL PERFORMANCE EVALUATION")
print("-" * 65)

for name, model in trained_models.items():

    y_pred = model.predict(X_test)

    predictions[name] = y_pred

    mae = mean_absolute_error(y_test, y_pred)

    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    r2 = r2_score(y_test, y_pred)

    results.append({
        "Model": name,
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "R2": round(r2, 4)
    })

    print(f"\n{name}")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2:", round(r2, 4))

performance = pd.DataFrame(results)

performance.to_csv(
    OUTPUT_DIR / "model_performance.csv",
    index=False
)

print("\nMODEL COMPARISON")
print("-" * 65)
print(performance.to_string(index=False))

print("\nPerformance results saved successfully!")

# --------------------------------------------------
# SAVE BEST MODEL
# --------------------------------------------------

import joblib

best_model = trained_models["Random Forest"]

MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(exist_ok=True)

joblib.dump(
    best_model,
    MODEL_DIR / "week6_random_forest_model.pkl"
)

print("\nBest model: Random Forest")

print(
    "Model saved at:",
    MODEL_DIR / "week6_random_forest_model.pkl"
)

print("\nBest forecasting model saved successfully!")
# --------------------------------------------------
# PREDICTION RESULTS AND VISUALIZATIONS
# --------------------------------------------------

import matplotlib.pyplot as plt

best_predictions = predictions["Random Forest"]

prediction_results = pd.DataFrame({
    "Pickup_Hour": df.loc[y_test.index, "pickup_hour_datetime"].values,
    "Actual_Demand": y_test.values,
    "Predicted_Demand": best_predictions
})

prediction_results.to_csv(
    OUTPUT_DIR / "random_forest_predictions.csv",
    index=False
)

# Actual vs Predicted Demand
plt.figure(figsize=(14, 6))

plt.plot(
    prediction_results["Pickup_Hour"],
    prediction_results["Actual_Demand"],
    label="Actual Demand"
)

plt.plot(
    prediction_results["Pickup_Hour"],
    prediction_results["Predicted_Demand"],
    label="Predicted Demand"
)

plt.title("Actual vs Predicted Hourly Taxi Demand")
plt.xlabel("Date and Hour")
plt.ylabel("Number of Trips")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "actual_vs_predicted_demand.png",
    dpi=300
)

plt.close()

# Prediction Error Distribution
prediction_results["Prediction_Error"] = (
    prediction_results["Actual_Demand"]
    - prediction_results["Predicted_Demand"]
)

plt.figure(figsize=(10, 6))

plt.hist(
    prediction_results["Prediction_Error"],
    bins=25
)

plt.title("Random Forest Prediction Error Distribution")
plt.xlabel("Prediction Error (Actual - Predicted)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "prediction_error_distribution.png",
    dpi=300
)

plt.close()

# Feature Importance
feature_importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": best_model.feature_importances_
}).sort_values(
    by="Importance",
    ascending=False
)

feature_importance.to_csv(
    OUTPUT_DIR / "feature_importance.csv",
    index=False
)

plt.figure(figsize=(10, 6))

plt.barh(
    feature_importance["Feature"],
    feature_importance["Importance"]
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Importance")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "random_forest_feature_importance.png",
    dpi=300
)

plt.close()

print("\nPREDICTION OUTPUTS GENERATED SUCCESSFULLY!")
print("Prediction CSV saved.")
print("Actual vs predicted chart saved.")
print("Prediction error chart saved.")
print("Feature importance chart saved.")

print("\nFEATURE IMPORTANCE")
print(feature_importance.to_string(index=False))