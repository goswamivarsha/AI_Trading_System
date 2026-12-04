# AI-Based Stock Market Analysis and Prediction System

## 1. Project Overview

The AI-Based Stock Market Analysis and Prediction System is a Machine Learning project developed using Python and Streamlit.

The main objective of this project is to analyze historical stock market data and predict possible stock market signals using a Random Forest Classifier.

The system collects two years of daily historical stock market data through the Yahoo Finance API using the `yfinance` library. It processes the collected data, trains a Machine Learning model, and generates BUY, HOLD, and SELL predictions.

An interactive dashboard is developed to display stock information, price charts, technical indicators, and prediction results.

## 2. Project Objectives

- Collect historical stock market data.
- Analyze daily stock price movements.
- Perform data preprocessing and feature engineering.
- Train a Random Forest Classification model.
- Generate BUY, HOLD, and SELL prediction signals.
- Analyze stock trends using technical indicators.
- Display stock market information through an interactive dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web dashboard |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest Classifier | Stock signal prediction |
| yfinance | Historical stock data collection |
| Plotly | Interactive charts |
| SQLite | Database management |

## 4. Dataset Collection

Historical stock market data is collected using Yahoo Finance through the Python `yfinance` library.

**Dataset Duration:** 2 Years

**Data Frequency:** Daily

**Selected Stock Symbols:**
- RELIANCE.NS – Reliance Industries
- TCS.NS – Tata Consultancy Services
- INFY.NS – Infosys
- HDFCBANK.NS – HDFC Bank

### Dataset Features

- Open
- High
- Low
- Close
- Adjusted Close
- Volume

## 5. Data Preprocessing

The collected historical data is prepared for Machine Learning.

The preprocessing workflow includes:
- Loading historical stock data.
- Checking and handling missing values.
- Preparing relevant input features.
- Organizing data for model training and prediction.

## 6. Technical Indicators

The system uses technical indicators to analyze stock market trends.

**SMA (Simple Moving Average):**
- SMA 20
- SMA 50

**RSI (Relative Strength Index):**

Used to analyze price momentum and potential overbought or oversold conditions.

**MACD (Moving Average Convergence Divergence):**

Used to analyze momentum and possible trend changes.

## 7. Machine Learning Algorithm

### Random Forest Classifier

This project uses the Random Forest Classifier algorithm for stock market signal prediction.

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to generate a classification result.

**Working Process:**

1. Collect historical stock market data.
2. Prepare and preprocess the dataset.
3. Extract relevant features.
4. Train the Random Forest Classifier.
5. Evaluate the trained model.
6. Generate stock prediction signals.

### Prediction Classes

- BUY – Indicates a potential buying signal.
- HOLD – Indicates a potential holding signal.
- SELL – Indicates a potential selling signal.

These predictions are model-generated signals, not guaranteed market outcomes.

## 8. Dashboard Features

The application provides an interactive Streamlit dashboard with the following modules:

- Dashboard – Stock market overview.
- Watchlist – Track selected stocks.
- Portfolio – Manage stock investment information.
- Model Comparison – View model performance information.
- Indicators – Analyze technical indicators.
- History – View historical records.
- Profile – User profile section.
- PDF/CSV Reports – Report and data export features.
- Admin Dashboard – Administrative section.

## 9. Project Structure

```text
AI_Trading_System/
│
├── app.py
├── model.pkl
├── .gitignore
│
├── assets/
│   ├── logo.png
│   └── .streamlit/
│       └── config.toml
│
├── data/
│   └── reliance_stock.csv
│
└── notebooks/
    └── 01_Data_Collection..ipynb
```

## 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/goswamivarsha/AI_Trading_System.git
```

### Step 2: Open the Project Folder

```bash
cd AI_Trading_System
```

### Step 3: Install Required Libraries

```bash
pip install streamlit pandas numpy scikit-learn yfinance plotly
```

### Step 4: Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your web browser.

## 11. Future Scope

- Improve prediction performance through model optimization.
- Add more historical stock datasets.
- Explore additional Machine Learning algorithms.
- Improve stock trend analysis.
- Integrate more real-time market data features.
- Enhance dashboard functionality.

## 12. Disclaimer

This project is developed for educational and academic purposes. Stock market predictions are based on historical data and Machine Learning analysis. Predictions are not guaranteed and should not be treated as financial advice.

## 13. Developer

**Varsha Goswami**

Machine Learning Project
