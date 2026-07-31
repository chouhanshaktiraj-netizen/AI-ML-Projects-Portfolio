<div align="center">

# 💰 Adult Census Income Classification

### Predicting Whether an Individual Earns More Than **$50K per Year** Using Multiple Machine Learning Classification Algorithms

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-blue?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue?logo=numpy)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

</p>

</div>

---

# 📖 Project Overview

The **Adult Census Income Classification** project applies supervised machine learning techniques to predict whether an individual's annual income exceeds **$50,000** based on demographic, educational, and employment-related information.

The project compares multiple classification algorithms using a complete machine learning workflow including data preprocessing, feature engineering, model training, evaluation, and performance comparison.

This project demonstrates practical applications of classification algorithms in socio-economic data analysis and predictive analytics.

---

# 🎯 Objectives

- Predict whether annual income exceeds **$50K**.
- Compare the performance of multiple classification algorithms.
- Perform comprehensive data preprocessing.
- Apply feature engineering techniques.
- Evaluate models using multiple performance metrics.
- Build an end-to-end machine learning classification pipeline.

---

# 📊 Dataset

## Source

**Adult Census Income Dataset**

https://www.kaggle.com/datasets/priyamchoksi/adult-census-income-dataset

### Dataset Statistics

| Property | Value |
|-----------|-------|
| Records | ~32,561 |
| Features | 14 |
| Target Classes | 2 |
| Task | Binary Classification |

### Target Variable

| Income |
|----------|
| <=50K |
| >50K |

---

# 📌 Features Used

The dataset contains demographic and employment information such as:

- Age
- Workclass
- Education
- Education Number
- Marital Status
- Occupation
- Relationship
- Race
- Gender
- Capital Gain
- Capital Loss
- Hours Per Week
- Native Country

---

# ⚙️ Project Workflow

```
Dataset Collection
        │
        ▼
Data Understanding
        │
        ▼
Data Cleaning
        │
        ▼
Missing Value Handling
        │
        ▼
Feature Engineering
        │
        ▼
One-Hot Encoding
        │
        ▼
Train-Test Split
        │
        ▼
Feature Scaling
        │
        ▼
Model Training
        │
        ▼
Performance Evaluation
        │
        ▼
Model Comparison
```

---

# 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Removed duplicate records
- Replaced missing values
- Cleaned categorical variables
- One-Hot Encoding of categorical features
- Binary Encoding of target labels
- Standard Feature Scaling
- Stratified Train-Test Split (80:20)

---

# 🤖 Machine Learning Models

Five supervised learning algorithms were implemented and compared.

| Model | Purpose |
|--------|----------|
| Logistic Regression | Linear binary classification |
| Decision Tree | Tree-based classification |
| Random Forest | Ensemble learning |
| K-Nearest Neighbors | Distance-based classification |
| Support Vector Machine (SVM) | Maximum-margin classifier |

---

# 📈 Evaluation Metrics

Each model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix

These metrics provide a comprehensive comparison of classifier performance.

---

# 📊 Results

The trained models successfully classify individuals into income categories based on census information.

Performance comparison includes:

- Classification Accuracy
- Precision
- Recall
- F1 Score
- ROC Curve Analysis

> Refer to the notebook for detailed performance comparison tables and visualizations.

---

# 📷 Project Screenshots

Create a folder named **screenshots** and include images such as:

```
screenshots/

├── dataset_preview.png
├── missing_values.png
├── feature_encoding.png
├── confusion_matrix.png
├── model_comparison.png
├── roc_curve.png
└── accuracy_chart.png
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Jupyter Notebook
- KaggleHub

---

# 📂 Project Structure

```
Adult-Census-Income-Classification/

│
├── Assignment.ipynb
├── README.md
├── requirements.txt
├── LICENSE
│
├── screenshots/
│   ├── dataset_preview.png
│   ├── confusion_matrix.png
│   ├── model_comparison.png
│   ├── roc_curve.png
│   └── accuracy_chart.png
│
└── data/
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/Adult-Census-Income-Classification.git
```

Move into the project directory:

```bash
cd Adult-Census-Income-Classification
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```
Assignment Akshat Garg.ipynb
```

---

# 📦 Requirements

```
numpy
pandas
scikit-learn
matplotlib
seaborn
jupyter
kagglehub
```

---

# 🔮 Future Improvements

- Hyperparameter Tuning
- XGBoost Classifier
- LightGBM
- CatBoost
- Feature Selection
- Cross Validation
- Ensemble Voting
- Model Deployment using Flask
- Docker Containerization

---

# 🎓 Learning Outcomes

This project demonstrates practical understanding of:

- Data Cleaning
- Feature Engineering
- Binary Classification
- Machine Learning Algorithms
- Model Evaluation
- Performance Comparison
- Scikit-learn Pipeline
- Predictive Analytics

---

# 👨‍💻 Author

**Shaktiraj Singh Chouhan**

Integrated M.Tech (Artificial Intelligence)

VIT Bhopal University

**Registration Number:** 23MIM10143

**Application Number:** IN26010341

**Batch:** 1A

**Email:** shaktiraj.23mim10143@vitbhopal.ac.in

**GitHub**

https://github.com/chouhanshaktiraj-netizen

---

# 📄 License

This project is licensed under the MIT License.

---

<div align="center">

### ⭐ If you found this project useful, please consider giving it a Star!

</div>