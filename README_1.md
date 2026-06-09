# 🏠 Mumbai House Price Prediction

A machine learning web application that predicts residential property prices in Mumbai based on key features like location, area, and property type.

[![Python]
[![Streamlit]
[![scikit-learn]
[![Docker]

---

## 📌 Project Overview

Mumbai's real estate market is one of the most complex and expensive in India. This project uses a dataset of **76,000+ real property listings** to build a predictive model that estimates house prices in Lakhs (₹) based on:

- Property location (region/locality)
- Built-up area (sq. ft.)
- Number of BHKs
- Property type, status, and age

---

## 🔍 Demo

> **Live App:** *(https://mumbai-house-price-prediction-esvjdggeg7ncdjwyawucqw.streamlit.app/)
---

## 📂 Project Structure

```
Mumbai-House-Price-Prediction/
│
├── House_Price Prediction.ipynb   # EDA, preprocessing, model training
├── app.py                         # Streamlit web application
├── mumbai_houses_price_prediction.pickle  # Trained ML model
├── columns.json                   # Feature columns for prediction
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker containerization
└── README.md
```

---

## 📊 Dataset

| Feature | Description |
|---|---|
| `bhk` | Number of bedrooms |
| `type` | Apartment / Villa / Plot etc. |
| `locality` | Specific area within Mumbai |
| `area` | Built-up area in sq. ft. |
| `price` | Price (in Cr or Lac) |
| `price_unit` | Unit — `Cr` (Crore) or `L` (Lakh) |
| `region` | Broader region (e.g., Western Suburbs, South Mumbai) |
| `status` | Ready to Move / Under Construction |
| `age` | New / Resale |

**Dataset size:** 76,038 rows | 9 columns

> Prices are normalized to **Lakhs (₹)** before training to handle mixed Crore/Lakh units.

---

## ⚙️ Tech Stack

| Category | Tools Used |
|---|---|
| Language | Python 3.8+ |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | scikit-learn (Linear Regression) |
| Web App | Streamlit |
| Deployment | Docker |
| Model Persistence | Pickle |

---

## 🧠 Model Details

- **Algorithm:** Linear Regression with One-Hot Encoding for location features
- **Target Variable:** House price in Lakhs (₹), log-transformed for normalization
- **R² Score:** ~0.95 (train & test)
- **Cross-Validation:** K-Fold CV consistently around 0.945
- **Features used:** Area (sq. ft.), BHK, Region (OHE)

### Model Pipeline
```
Raw Data → Price Normalization (Cr→Lakhs) → EDA → 
Feature Engineering → One-Hot Encoding → 
Log Transform (target) → Linear Regression → Evaluation → Pickle Export
```

---

## 🚀 How to Run Locally

### Option 1 — Run with Python

```bash
# Clone the repository
git clone https://github.com/Rishabh8467-tiwari/Mumbai-House-Price-Prediction.git
cd Mumbai-House-Price-Prediction

# Install dependencies
pip install -r requirements.txt

# Run the Streamlit app
streamlit run app.py
```

### Option 2 — Run with Docker

```bash
# Build the Docker image
docker build -t mumbai-house-price .

# Run the container
docker run -p 8501:8501 mumbai-house-price
```

Then open `http://localhost:8501` in your browser.

---

## 🖥️ App Usage

1. Select the **region** from the dropdown (e.g., Western Suburbs, Thane)
2. Enter the **area** in square feet
3. Select number of **BHKs**
4. Click **Predict** to get the estimated price in Lakhs (₹)

---

## 📈 EDA Highlights

- Price distribution is right-skewed — log transformation applied
- Western Suburbs and Thane have the highest listing volume
- Price per sq. ft. average: ~₹15,000 (median ₹13,000)
- Strong positive correlation between area and price

---

## 🐛 Known Issues / Future Improvements

- [ ] Add bathrooms, parking, and furnishing status as features
- [ ] Experiment with Random Forest / XGBoost for better accuracy
- [ ] Add confidence interval to price prediction
- [ ] Integrate live property listing API for real-time data

---

## 👤 Author

**Rishabh Tiwari**  
Data Analyst | ML Enthusiast  
📍 Mumbai, India



---

