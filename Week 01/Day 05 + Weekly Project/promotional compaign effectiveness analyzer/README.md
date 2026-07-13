<div align="center">

# 📊 Promotional Campaign Effectiveness Analyzer

### *AI-Powered Marketing Intelligence — Train. Predict. Dominate.*

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML%20Engine-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-Modern%20GUI-1F6FEB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/TomSchimansky/CustomTkinter)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

<br/>

> **Upload your campaign data → Let AI find what works → Apply predictions to new data**  
> *No data science knowledge required.*

<br/>

[![Open Repo](https://img.shields.io/badge/⭐%20Star%20this%20Repo-yellow?style=for-the-badge)](https://github.com/musfiraahmed31/promotional_campaign_efectiveness)
[![Report Bug](https://img.shields.io/badge/🐛%20Report%20Bug-red?style=for-the-badge)](https://github.com/musfiraahmed31/promotional_campaign_efectiveness/issues)
[![Request Feature](https://img.shields.io/badge/💡%20Request%20Feature-blue?style=for-the-badge)](https://github.com/musfiraahmed31/promotional_campaign_efectiveness/issues)

</div>

---

## 🌟 What Is This?

The **Promotional Campaign Effectiveness Analyzer** is a desktop AI application that helps marketers and business analysts **understand which marketing tactics actually drive results** — using machine learning under the hood, with zero coding required.

Just upload your historical campaign CSV, choose what you're trying to predict (e.g., *Did the customer buy?*), select your marketing variables, and the AI does the rest. It even lets you **apply the learned model to brand-new customer data** to predict outcomes before spending a single rupee.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📂 **CSV Data Upload** | Load any campaign dataset in seconds |
| 🎯 **Flexible Target Selection** | Choose any column as the prediction goal |
| ☑️ **Feature Toggle Panel** | Select/deselect which tactics to include in analysis |
| 🤖 **Random Forest ML Engine** | Industry-grade classifier with balanced class weighting |
| 📈 **Feature Importance Chart** | Visual ranking of your most effective marketing tactics |
| 🔲 **Confusion Matrix** | See exactly where predictions succeed and fail |
| 📝 **Executive Report** | Plain-English business insights with ROI recommendations |
| 🔮 **New Data Prediction** | Apply trained model to fresh customer data |
| 💾 **Save Report & Predictions** | Export analysis report (`.txt`) and predictions (`.csv`) |
| 🌙 **Dark Mode UI** | Premium dark-themed interface with CustomTkinter |

---

## 🖥️ App Preview

```
┌──────────────────────────────────────────────────────────────────┐
│  🎯 Campaign Analyzer          [Dark Mode Premium UI]            │
├─────────────────────┬────────────────────────────────────────────┤
│                     │  Analysis Results             [Save Report]│
│  1. Upload Data     │  ─────────────────────────────────────────│
│  2. Select Target   │  Overall Accuracy:  87.3%                  │
│  3. Pick Features   │  Prediction Precision: 85.1%              │
│  ☑ age              │                                            │
│  ☑ campaign         │  Top Drivers:                              │
│  ☑ duration         │   ✓ Duration          42.1%               │
│  ☑ job              │   ✓ Campaign           18.3%               │
│  ☑ balance          │   ✓ Age                12.7%               │
│                     │                                            │
│  4. [▶ Run Analysis]│  [Bar Chart]   [Confusion Matrix]         │
│  5. [🔮 Predict]    │                                            │
└─────────────────────┴────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

- Python **3.8 or higher**
- pip (Python package manager)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/musfiraahmed31/promotional_campaign_efectiveness.git
cd promotional_campaign_efectiveness
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the App

```bash
python main.py
```

That's it! 🎉 The app window will open instantly.

---

## 📖 How to Use

```
Step 1 ──► Click "Upload Data (CSV)"         →  Load your historical campaign data
Step 2 ──► Select "What are we predicting?"  →  Pick the outcome column (e.g., "purchased")
Step 3 ──► Check/uncheck marketing tactics   →  Choose which columns to include
Step 4 ──► Click "Run Campaign Analysis"     →  AI trains and evaluates the model
Step 5 ──► Review charts & business report   →  Understand what drives your results
Step 6 ──► Click "Apply Findings to New Data"→  Predict outcomes on fresh customer data
Step 7 ──► Save predictions as CSV           →  Export results for your team
```

---

## 📁 Project Structure

```
📦 promotional_campaign_efectiveness/
 ┣ 📄 main.py              ← Main GUI application (CustomTkinter)
 ┣ 📄 model.py             ← ML engine (Random Forest, preprocessing, prediction)
 ┣ 📄 run_test.py          ← Quick test script
 ┣ 📄 requirements.txt     ← Python dependencies
 ┣ 📄 README.md            ← You are here!
 ┣ 📁 data/
 ┃  ┣ 📄 sample_data.csv           ← Sample dataset to try the app
 ┃  ┗ 📄 kaggle_bank_marketing.csv ← Real-world bank marketing dataset
```

---

## 🧠 How the AI Works

```
📂 Your CSV Data
       │
       ▼
┌─────────────────────────────────────┐
│  1. Data Preprocessing              │
│     • Handles missing values        │
│     • Encodes categorical columns   │
│     • Scales numeric features       │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  2. Random Forest Classifier        │
│     • 100 decision trees            │
│     • Balanced class weighting      │
│     • 80/20 train-test split        │
└──────────────────┬──────────────────┘
                   │
                   ▼
┌─────────────────────────────────────┐
│  3. Evaluation & Insights           │
│     • Accuracy, Precision, Recall   │
│     • Feature importance ranking    │
│     • Confusion matrix              │
│     • Plain-English business report │
└─────────────────────────────────────┘
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `scikit-learn` | latest | ML model, preprocessing, evaluation |
| `pandas` | latest | Data loading and manipulation |
| `numpy` | latest | Numerical computations |
| `matplotlib` | latest | Charts and confusion matrix plots |
| `customtkinter` | latest | Modern dark-mode GUI |
| `joblib` | (with sklearn) | Model save/load |

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 🗂️ Sample Dataset

A real-world **Bank Marketing Dataset** (from Kaggle) is included in the `/data` folder so you can test the app immediately:

- **File:** `kaggle_bank_marketing.csv`
- **Target Column:** `y` (did the client subscribe to a term deposit?)
- **Features:** age, job, marital status, education, balance, campaign duration, etc.

> ✅ Load it, select `y` as target, check all features, and click **Run Campaign Analysis** to see it in action!

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/AmazingFeature`
3. **Commit** your changes: `git commit -m "Add AmazingFeature"`
4. **Push** to branch: `git push origin feature/AmazingFeature`
5. **Open** a Pull Request

[![Fork Repo](https://img.shields.io/badge/🍴%20Fork%20this%20Repo-lightgrey?style=for-the-badge)](https://github.com/musfiraahmed31/promotional_campaign_efectiveness/fork)

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for more information.

---

## 👩‍💻 Author

<div align="center">

**Musfira Ahmed**  
*M-Tech Internship — Week 01 Weekly Project*

[![GitHub](https://img.shields.io/badge/GitHub-musfiraahmed31-181717?style=for-the-badge&logo=github)](https://github.com/musfiraahmed31)

</div>

---

<div align="center">

*Built with ❤️ using Python, Scikit-Learn & CustomTkinter*

⭐ **If this project helped you, please give it a star!** ⭐

</div>
