# Bank Term Deposit Subscription Predictor  
**3x Higher Conversion • XGBoost • Precision Marketing**

[![GitHub](https://img.shields.io/badge/GitHub-View%20Code-blue?logo=github)](https://github.com/yourname/bank-term-deposit-ai)  
![Python](https://img.shields.io/badge/Python-3.11-blue)  
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)  
![License](https://img.shields.io/badge/License-MIT-green)

---

## Project Overview  
A **predictive AI system** that forecasts whether a bank customer will **subscribe to a term deposit (Yes/No)** during a marketing campaign.  
Uses **16 customer features** (age, job, balance, call duration, etc.) to help banks **target high-potential clients** and **maximize ROI**.

---

## Key Features  
- **XGBoost Classifier** → **High-precision targeting**  
- **16 Engineered Features** → Behavioral + demographic + campaign data  
- **Real-Time Web Prediction** → Flask + HTML  
- **Probability Scoring** → Prioritize top 10% of leads  
- **Actionable Insights** → Focus calls on high-probability customers  

---

## Live Demo (Local Run)  
Run `python app.py` → Open: [http://127.0.0.1:5000](http://127.0.0.1:5000)  
*(Enter customer data → get subscription probability instantly)*

---

## Model Performance  
| Metric | Score |
|-------|--------|
| **ROC-AUC** | `0.930` |
| **Average Precision (AP)** | `0.899` |
| **Accuracy** | `~91%` |
| **Top 10% Capture Rate** | `~65%` of all Yes |

---

## How to Run Locally  

```bash
pip install -r requirements.txt
python app.py