# Crop Yield Prediction (Agri AI)

This project builds a machine learning pipeline to **predict crop yield** using agricultural data from India.

The goal is to support **data-driven farming decisions** using historical crop and environmental data.


## Project Objective

The model predicts **crop yield** based on features such as:

- Crop type
- Crop year
- Season
- State
- Cultivated area
- Annual rainfall
- Fertilizer usage
- Pesticide usage

This project can help provide **farmer recommendation insights** and improve agricultural planning.


## Dataset

This project uses a crop yield dataset for India.

### Expected dataset path

After extraction, the project should contain:

```bash
data/crop_yield.csv
```

### If your dataset is compressed

You can keep the dataset in the repository as:

```bash
data/crop_yield.zip
```

or

```bash
data/crop_yield.csv.zip
```

Then extract it so the CSV becomes:

```bash
data/crop_yield.csv
```

---

## Why the dataset is zipped

The raw dataset can be large.  
Keeping it in compressed form makes it easier to:

- upload to GitHub
- share with contributors
- reduce repository size

---

## Project Structure

```bash
crop_yield_project/
│
├── data/
│   ├── crop_yield.zip          # or crop_yield.csv.zip
│   └── crop_yield.csv          # extracted file used by the script
│
├── models/
│   └── crop_yield_model.pkl
│
├── results/
│   ├── regression_report.txt
│   ├── sample_predictions.csv
│   ├── actual_vs_predicted.png
│   └── farmer_recommendation_insights.txt
│
├── train_crop_yield.ipynb
└── README.md
```

---

## Features Used

The model uses the following features:

- `Crop`
- `Crop_Year`
- `Season`
- `State`
- `Area`
- `Annual_Rainfall`
- `Fertilizer`
- `Pesticide`

### Target Variable

- `Yield`

---

## Important Note About Production

The dataset also contains:

- `Production`

This column is **not used for training** in this project because it is strongly related to `Yield` and may cause **data leakage**.

This makes the model more realistic and trustworthy.

---

## Machine Learning Approach

This project uses:

- **Model:** `RandomForestRegressor`
- **Categorical encoding:** `OneHotEncoder`
- **Missing value handling:** `SimpleImputer`

---

## Requirements

Install Python 3.10+ and these libraries:

```bash
pip install numpy pandas matplotlib scikit-learn joblib
```

---

## Create Virtual Environment

### Windows PowerShell

```bash
python -m venv agri_env
.\agri_env\Scripts\Activate.ps1
pip install numpy pandas matplotlib scikit-learn joblib
```

### Windows CMD

```bash
python -m venv agri_env
agri_env\Scripts\activate.bat
pip install numpy pandas matplotlib scikit-learn joblib
```

### Mac/Linux

```bash
python3 -m venv agri_env
source agri_env/bin/activate
pip install numpy pandas matplotlib scikit-learn joblib
```

---

## Extract the Dataset

### If the dataset is `crop_yield.zip`

#### Windows PowerShell

```powershell
Expand-Archive -Path .\data\crop_yield.zip -DestinationPath .\data -Force
```

#### Mac/Linux

```bash
unzip data/crop_yield.zip -d data
```

### If the dataset is `crop_yield.csv.zip`

#### Windows PowerShell

```powershell
Expand-Archive -Path .\data\crop_yield.csv.zip -DestinationPath .\data -Force
```

#### Mac/Linux

```bash
unzip data/crop_yield.csv.zip -d data
```

After extraction, verify this file exists:

```bash
data/crop_yield.csv
```

---

## Run the Project

```bash
python train_crop_yield.ipynb
```

---

## What the Script Does

The script:

1. Loads the crop yield dataset
2. Cleans the data
3. Separates input features and target
4. Encodes categorical columns
5. Trains a regression model
6. Predicts crop yield
7. Evaluates the model
8. Generates farmer recommendation insights
9. Saves results and trained model

---

## Model Evaluation Metrics

The project evaluates the model using:

- **MAE** (Mean Absolute Error)
- **RMSE** (Root Mean Squared Error)
- **R² Score**

These metrics help measure how well the model predicts crop yield.

---

## Output Files

After running the script, these files are generated:

```bash
results/regression_report.txt
results/sample_predictions.csv
results/actual_vs_predicted.png
results/farmer_recommendation_insights.txt
models/crop_yield_model.pkl
```

---

## Example Outputs

### `regression_report.txt`
Contains:

- MAE
- RMSE
- R² Score

### `sample_predictions.csv`
Shows sample actual vs predicted yield values.

### `actual_vs_predicted.png`
A scatter plot comparing actual and predicted crop yield.

### `farmer_recommendation_insights.txt`
Contains simple recommendation insights based on dataset patterns.

---

## Farmer Recommendation Insights

This project generates useful agricultural insights such as:

- crops with higher average yield
- states with better productivity
- seasons with stronger average performance

These insights can support:

- crop planning
- seasonal decisions
- yield improvement strategies

---

## Example Use Case

A farmer or agriculture planner can use this system by entering:

- crop type
- state
- season
- cultivated area
- rainfall
- fertilizer usage
- pesticide usage

The model then estimates the **expected crop yield**.

---

## Future Improvements

Possible next improvements:

- Add temperature and soil data
- Build a recommendation system for best crop selection
- Add feature importance visualization
- Create a web app for farmers
- Compare multiple regression models

---

## Internship Summary

This project demonstrates:

- data preprocessing
- agricultural data analysis
- regression modeling
- prediction system development
- recommendation insight generation

It is useful for **Agri AI** and **smart farming applications**.

---

## Author

Developed as part of an internship task on **Crop Yield Prediction (Agri AI)**.
