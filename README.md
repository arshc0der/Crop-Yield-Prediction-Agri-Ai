
# 🌾 Crop Yield Prediction (Agri AI)
### Machine Learning-Based Agricultural Yield Forecasting for India

<p align="center">
  <img src="https://raw.githubusercontent.com/arshc0der/Crop-Yield-Prediction-Agri-Ai/refs/heads/main/results/preview/preview.png" width="85%" alt="Actual vs Predicted Crop Yield"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-Completed-brightgreen.svg" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/ML-Regression-orange" />
  <img src="https://img.shields.io/badge/Domain-Agri%20AI-green" />
  <img src="https://img.shields.io/badge/Model-Random%20Forest-success" />
  <img src="https://img.shields.io/badge/scikit--learn-Enabled-f7931e?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-blueviolet" />
  <img src="https://img.shields.io/badge/R2-0.9800-brightgreen" />
  <img src="https://img.shields.io/badge/MAE-9.8403-yellow" />
  <img src="https://img.shields.io/badge/RMSE-126.5291-red" />
  <img src="https://img.shields.io/github/license/arshc0der/Crop-Yield-Prediction-Agri-Ai?color=green" />
  <img src="https://img.shields.io/github/stars/arshc0der/Crop-Yield-Prediction-Agri-Ai?style=social" />
  <img src="https://img.shields.io/github/forks/arshc0der/Crop-Yield-Prediction-Agri-Ai?style=social" />
  <img src="https://img.shields.io/github/issues/arshc0der/Crop-Yield-Prediction-Agri-Ai" />
  <img src="https://img.shields.io/github/last-commit/arshc0der/Crop-Yield-Prediction-Agri-Ai" />
</p>

---

## 🚀 Overview

This project builds a **machine learning pipeline to predict crop yield** using historical agricultural data from India.

The objective is to support **data-driven farming and agricultural planning** by learning relationships between crop yield and key farming factors such as:

- crop type
- year
- season
- state
- cultivated area
- annual rainfall
- fertilizer usage
- pesticide usage

It also generates **farmer recommendation insights** to help identify high-yield crops, productive states, and strong-performing seasons.

---

## 🎯 Project Objective

The main goals of this project are to:

- predict crop yield using agricultural and environmental features
- analyze yield patterns across crops, states, and seasons
- support smarter farming decisions with machine learning
- provide interpretable outputs and insights for Agri AI applications

---

## 📊 Final Results

### Regression Performance

```text
MAE  : 9.8403
RMSE : 126.5291
R2   : 0.9800
````

### Interpretation

* **MAE = 9.8403** → average prediction error is low relative to the scale of the dataset
* **RMSE = 126.5291** → larger errors exist for some records, likely due to high-yield outliers
* **R² = 0.9800** → the model explains **98% of the variance**, showing very strong predictive performance

---

## 🌱 Farmer Recommendation Insights

### Top 5 Crops by Average Yield

```text
- Coconut   : 8652.000
- Sugarcane : 51.727
- Banana    : 26.851
- Tapioca   : 16.667
- Potato    : 13.332
```

### Top 5 States by Average Yield

```text
- Goa          : 354.780
- Puducherry   : 346.513
- Kerala       : 276.611
- West Bengal  : 266.898
- Tamil Nadu   : 226.050
```

### Average Yield by Season

```text
- Whole Year : 412.995
- Winter     : 5.287
- Autumn     : 3.917
- Summer     : 2.997
- Kharif     : 2.482
- Rabi       : 1.989
```

These insights can help support:

* crop planning
* seasonal decision-making
* state-level productivity analysis
* yield-focused farming strategies

---

## 🧠 Dataset

This project uses an **India crop yield dataset** containing agricultural production-related records.

### Features Used

* `Crop`
* `Crop_Year`
* `Season`
* `State`
* `Area`
* `Annual_Rainfall`
* `Fertilizer`
* `Pesticide`

### Target Variable

* `Yield`

---

## ⚠️ Important Note About Data Leakage

The dataset may also contain:

* `Production`

This column is **not used for model training** because it is strongly related to yield and may introduce **data leakage**.

Excluding it makes the model more realistic and more reliable for practical prediction.

---

## 📂 Expected Dataset Path

After extraction, your project should contain:

```bash
data/crop_yield.csv
```

If the dataset is compressed, it may also exist as:

```bash
data/crop_yield.zip
```

or

```bash
data/crop_yield.csv.zip
```

After extraction, ensure this file exists:

```bash
data/crop_yield.csv
```

---

## 🏗 Project Structure

```text
Crop-Yield-Prediction-Agri-Ai/
│
├── data/
│   ├── crop_yield.zip               # optional compressed dataset
│   ├── crop_yield.csv.zip           # optional compressed dataset
│   └── crop_yield.csv               # extracted dataset used for training
│
├── models/
│   └── crop_yield_model.pkl         # saved trained model
│
├── results/
│   ├── regression_report.txt
│   ├── sample_predictions.csv
│   ├── actual_vs_predicted.png
│   └── farmer_recommendation_insights.txt
│
├── train_crop_yield.ipynb
├── README.md
└── .gitignore
```

---

## ⚙️ Machine Learning Approach

This project uses:

* **Model:** `RandomForestRegressor`
* **Categorical Encoding:** `OneHotEncoder`
* **Missing Value Handling:** `SimpleImputer`

This combination works well for mixed agricultural tabular data and provides strong regression performance.

---

## 🧰 Tech Stack

* **Python**
* **NumPy**
* **Pandas**
* **Matplotlib**
* **scikit-learn**
* **joblib**

---

## 📦 Installation

Install Python 3.10+ and the required libraries:

```bash
pip install numpy pandas matplotlib scikit-learn joblib
```

---

## 🐍 Virtual Environment Setup

### Windows PowerShell

```powershell
python -m venv agri_env
.\agri_env\Scripts\Activate.ps1
pip install numpy pandas matplotlib scikit-learn joblib
```

### Windows CMD

```cmd
python -m venv agri_env
agri_env\Scripts\activate.bat
pip install numpy pandas matplotlib scikit-learn joblib
```

### macOS / Linux

```bash
python3 -m venv agri_env
source agri_env/bin/activate
pip install numpy pandas matplotlib scikit-learn joblib
```

---

## 📥 Extract the Dataset

### If your file is `crop_yield.zip`

#### Windows PowerShell

```powershell
Expand-Archive -Path .\data\crop_yield.zip -DestinationPath .\data -Force
```

#### macOS / Linux

```bash
unzip data/crop_yield.zip -d data
```

### If your file is `crop_yield.csv.zip`

#### Windows PowerShell

```powershell
Expand-Archive -Path .\data\crop_yield.csv.zip -DestinationPath .\data -Force
```

#### macOS / Linux

```bash
unzip data/crop_yield.csv.zip -d data
```

After extraction, verify:

```bash
data/crop_yield.csv
```

---

## ▶️ Run the Project

If you are using the notebook:

```bash
jupyter notebook
```

Then open:

```bash
train_crop_yield.ipynb
```

and run all cells.

> If you later convert the notebook into a Python script, you can add:
>
> ```bash
> python train_crop_yield.py
> ```

---

## 🔬 What the Pipeline Does

The workflow performs the following steps:

1. loads the crop yield dataset
2. cleans and preprocesses the data
3. selects relevant features and target
4. encodes categorical variables
5. handles missing values
6. trains a regression model
7. predicts crop yield on test data
8. evaluates model performance
9. generates recommendation insights
10. saves model and output files

---

## 📈 Model Evaluation Metrics

The model is evaluated using:

* **MAE** — Mean Absolute Error
* **RMSE** — Root Mean Squared Error
* **R² Score** — Coefficient of Determination

These metrics help measure both average error and overall model fit.

---

## 📁 Output Files

After running the project, the following files are generated:

```text
results/
├── regression_report.txt
├── sample_predictions.csv
├── actual_vs_predicted.png
└── farmer_recommendation_insights.txt

models/
└── crop_yield_model.pkl
```

---

## 🖼 Visual Result

### Actual vs Predicted Yield

<p align="center">
  <img src="https://raw.githubusercontent.com/arshc0der/Crop-Yield-Prediction-Agri-Ai/refs/heads/main/results/actual_vs_predicted.png" width="85%" alt="Actual vs Predicted Crop Yield"/>
</p>

This plot compares actual crop yield values with model predictions and helps visualize regression quality.

---

## 📝 Sample Predictions

Example rows from the generated predictions:

```csv
Crop,Crop_Year,Season,State,Area,Annual_Rainfall,Fertilizer,Pesticide,Actual_Yield,Predicted_Yield
Peas & beans (Pulses),2016,Kharif,Jammu and Kashmir,210.0,902.8,32182.5,73.5,3.82,0.9479475002166481
Maize,1999,Rabi,Odisha,8270.0,1484.3,877695.1,2232.9,1.395357143,1.8628310983156209
Potato,2016,Winter,Meghalaya,6341.0,3837.1,971758.25,2219.35,6.522727273,7.110803455110944
Ragi,2008,Autumn,Jharkhand,29768.73,1295.2,4258119.139,2679.1857,0.812857143,0.9256024551448387
Castor seed,2017,Kharif,Madhya Pradesh,8950.0,800.0,1409088.0,3401.0,0.508,0.9381230400996761
```

---

## 💡 Example Use Case

A farmer, analyst, or agriculture planner can provide:

* crop type
* state
* season
* cultivated area
* annual rainfall
* fertilizer usage
* pesticide usage

The model then estimates the **expected crop yield**, which can help in:

* resource planning
* crop strategy
* productivity forecasting
* agricultural decision support

---

## ✅ What This Project Demonstrates

* agricultural data preprocessing
* machine learning regression modeling
* crop yield prediction
* recommendation insight generation
* practical Agri AI problem solving
* result visualization and reporting

---

## ⚡ Current Strengths

* strong regression performance
* practical real-world agricultural application
* useful farmer-oriented insights
* structured pipeline for preprocessing, training, evaluation, and saving outputs
* good foundation for deployment as a decision support tool

---

## 🛣 Future Improvements

* [ ] add temperature, humidity, and soil features
* [ ] compare multiple regression models
* [ ] add feature importance visualization
* [ ] build a crop recommendation engine
* [ ] create a web dashboard for farmers
* [ ] add model explainability with SHAP
* [ ] deploy as a Flask / FastAPI app
* [ ] support district-level forecasting

---

## 📄 Example `.gitignore`

```gitignore
__pycache__/
*.pyc
agri_env/
models/
results/
data/*.csv
```

> Keep this based on whether you want to push model files and result images to GitHub.

---

## 🤝 Contributing

Contributions are welcome.

If you'd like to improve the model, add visualizations, build a web app, or extend the recommendation system, feel free to fork the repository and open a pull request.

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**arshc0der**

---

## 🌟 Repository Summary

This project is a practical implementation of:

* **crop yield prediction**
* **agricultural data analysis**
* **machine learning regression**
* **farmer recommendation insights**
* **Agri AI decision support**

If you found this project useful, consider giving it a **star** on GitHub.