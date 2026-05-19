<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Rajdhani&weight=700&size=40&duration=3000&pause=1000&color=E30000&center=true&vCenter=true&width=600&lines=FORD+PRICE+INTELLIGENCE;ML+%7C+Random+Forest+%7C+Streamlit" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-RandomForest-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3D+Viz-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)

<br/>

> **End-to-end Machine Learning pipeline on 17,966 real Ford vehicle listings — featuring a premium dark-themed Streamlit dashboard with 3D Plotly visualizations, live price prediction, and multi-model market analysis.**

<br/>

![R² Score](https://img.shields.io/badge/R²%20Score-0.91-e30000?style=flat-square)
![Vehicles](https://img.shields.io/badge/Vehicles%20Analysed-17%2C966-f0a500?style=flat-square)
![Models](https://img.shields.io/badge/Ford%20Models-25+-3b82f6?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)

</div>

---

## 🏎️ What Is This?

This project goes beyond a standard Jupyter notebook. It's a **complete data science product** — from raw CSV to a production-style interactive dashboard — built around predicting the market price of Ford used cars in the UK.

The ML model (Random Forest Regressor, R² = 0.91) is deployed inside a sleek Streamlit app with a dark automotive aesthetic, 3D exploratory charts, live gauge meters, and head-to-head model comparisons.

---

![Ford Price Intelligence Demo](assets/car_price_app.gif)
## ✨ App Features

| Feature | Description |
|---|---|
| 🎯 **Live Price Prediction** | Adjust sliders → instant valuation with confidence range |
| ⚡ **Speedometer Gauge** | Visual price gauge with Budget / Mid / Premium / Luxury tiers |
| 🔬 **3D Scatter Explorer** | Interactive 3D: Mileage × Year × Price and MPG × Engine × Price |
| 📊 **Market Analysis** | Price distribution, fuel type medians, transmission split, correlation heatmap |
| 🎬 **Animated Bubble Chart** | Year-by-year price evolution across all Ford models |
| 🕸️ **Radar Comparison** | Multi-metric spider chart for head-to-head model comparison |
| 📉 **Trend Analysis** | Price bands (min/mean/median/max) across years with scatter overlay |
| 🏆 **Model Rankings** | Avg price leaderboard across all 25+ Ford models |

---

## 🗂️ Project Structure

```
Ford-Car-Price-Prediction/
│
├── 📓 ford-car-price-prediction.ipynb     # Full EDA + modelling notebook
├── 🚀 app.py                              # Premium Streamlit dashboard
├── 📊 ford.xls                            # Dataset (17,966 Ford vehicles)
├── 🤖 Random_Forest_Heart_Prediction.pkl  # Trained Random Forest model
├── 📐 columns.pkl                         # Encoded feature column names
├── ⚖️  scaler.pkl                         # StandardScaler (numerical features)
└── 📄 README.md
```

---

## 🔬 ML Pipeline

```
Raw Data (ford.csv — 17,966 rows)
         │
         ▼
┌─────────────────────┐
│  1. Data Inspection  │  .shape · .describe() · .info() · null checks
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  2. EDA              │  Price dist · Correlation heatmap · 3D scatter
│                      │  Box plots: year / engine / fuel / transmission
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  3. Feature Eng.     │  price_bins (pd.cut) · X/y split
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  4. Encoding         │  One-Hot (model, transmission, fuelType)
│                      │  Label Encoding comparison
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  5. Scaling          │  StandardScaler → year, mileage, tax, mpg, engineSize
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  6. Model Training   │  Random Forest Regressor
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  7. Evaluation       │  R² = 0.91 · Adjusted R²
└─────────────────────┘
```

---

## 📊 Dataset

| Attribute | Details |
|---|---|
| **Source** | Kaggle — `adhurimquku/ford-car-price-prediction` |
| **Rows** | 17,966 vehicles |
| **Features** | model, year, transmission, mileage, fuelType, tax, mpg, engineSize |
| **Target** | `price` (GBP £) |
| **Price Range** | £495 – £54,995 |
| **Year Range** | 1996 – 2060 |

---

## 📈 Results

| Metric | Score |
|---|---|
| **R² Score** | **0.91** |
| **Algorithm** | Random Forest Regressor |
| **Top Features** | year, mileage, engineSize, model |
| **Encoding** | One-Hot (model, transmission, fuelType) |
| **Scaling** | StandardScaler (numeric features) |

> **Key Insight:** Year and mileage are the two strongest price predictors. A 1-year increase in car age reduces value by ~£800 on average; every 10,000 additional miles drops price by ~£600.

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| **Data** | Pandas · NumPy |
| **Visualisation** | Plotly · Seaborn · Matplotlib |
| **ML** | Scikit-learn (RandomForestRegressor, StandardScaler, LabelEncoder) |
| **Dashboard** | Streamlit |
| **Styling** | Custom CSS · Rajdhani · Exo 2 fonts |

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/loisekk/Ford-Car-Price-Prediction.git
cd Ford-Car-Price-Prediction
```

### 2. Install dependencies

```bash
pip install streamlit plotly pandas scikit-learn joblib seaborn matplotlib
```

### 3. Run the Streamlit app

```bash
streamlit run app.py
```

### 4. Or explore the notebook

```bash
jupyter notebook ford-car-price-prediction.ipynb
```

---

## 💡 Key Learnings

- **Random Forest vs Linear Regression** — RF captures non-linear relationships (e.g., price drops sharply after 50k miles, not linearly), explaining the jump from ~0.79 to 0.91 R².
- **One-Hot Encoding** — avoids imposing artificial ordinal relationships on categorical features like car model and fuel type.
- **StandardScaler** — essential when features span vastly different ranges (mileage in thousands vs engine size in single digits).
- **Streamlit as ML deployment** — bridges the gap between a notebook experiment and something non-technical stakeholders can actually use.

---

## 👤 Author

<div align="center">

**Yash Brahmankar**
B.Tech AI & ML · OIST (2024–2028)

[![GitHub](https://img.shields.io/badge/GitHub-loisekk-181717?style=for-the-badge&logo=github)](https://github.com/loisekk)
[![Email](https://img.shields.io/badge/Email-yashbrahmankar95@gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:yashbrahmankar95@gmail.com)

</div>

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">
<sub>Built with 🏎️  and way too much Plotly · Ford Price Intelligence · 2026</sub>
</div>
