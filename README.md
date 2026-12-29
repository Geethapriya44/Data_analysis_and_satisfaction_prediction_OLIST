# Brazilian E-Commerce Customer Satisfaction Prediction

## 📌 Project Overview

This project focuses on analyzing Brazilian e-commerce data and building a machine learning model to predict customer satisfaction based on order-related information, payment details, delivery experience, and customer reviews.

The goal is to identify potentially dissatisfied customers and understand the factors that influence customer satisfaction, helping businesses improve customer experience and service quality.

## 🎯 Objectives

- Analyze customer, order, payment, product, and review data.
- Perform Exploratory Data Analysis (EDA) to identify patterns and trends.
- Clean and preprocess the data for machine learning.
- Engineer relevant features to improve predictive performance.
- Build and evaluate machine learning classification models.
- Analyze model performance using appropriate evaluation metrics.

## 📊 Dataset

This project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains information about e-commerce orders, customers, sellers, products, payments, delivery, and customer reviews.

**Dataset source:** [Olist Brazilian E-Commerce Dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Note: The original dataset is not included in this repository because of its size. Please download it from Kaggle if you want to reproduce the analysis.

## 🛠️ Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Jupyter Notebook
- Git and GitHub

## 🔄 Project Workflow

1. Data collection and integration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering
5. Target variable creation
6. Train-test splitting
7. Machine learning model training
8. Model evaluation and threshold analysis
9. Customer satisfaction prediction

## 🤖 Machine Learning Approach

Customer reviews are used to define satisfaction labels:

- **Satisfied:** Review score of 4 or 5
- **Dissatisfied:** Review score of 1 or 2
- **Neutral:** Review score of 3, excluded from binary classification

The model learns patterns from the available order and customer-related features to classify satisfaction.

Care is taken to avoid using information that would not be available at the intended prediction time.

## 📈 Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Precision-Recall AUC

Because dissatisfied customers may be harder to identify, precision and recall are particularly important for understanding model performance.

**Final model:** [Add your selected model]

**Final results:** [Add your actual evaluation metrics]

## 📁 Repository Structure

```text
olist-customer-satisfaction-prediction/
│
├── notebooks/              # Analysis and model development
├── analysis_output/         # Selected lightweight outputs
├── README.md
├── requirements.txt
└── .gitignore
```

Adjust this structure to match the files actually present in your repository.

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/Geethapriya44/Data_analysis_and_satisfaction_prediction_OLIST.git
```

### 2. Navigate to the project folder

```bash
cd Data_analysis_and_satisfaction_prediction_OLIST
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download the dataset

Download the Olist dataset from Kaggle and place the required CSV files in the appropriate data directory.

### 6. Run the notebooks

Open Jupyter Notebook or VS Code, then execute the notebooks in the order of the project workflow.

## 💡 Key Learning Outcomes

- Working with multiple related e-commerce datasets
- Data cleaning and feature engineering
- Exploratory data analysis and statistical insights
- Binary classification and model evaluation
- Handling imbalanced classification problems
- Version control and project documentation using Git and GitHub

## 🚀 Future Improvements

- Improve prediction performance through hyperparameter tuning and model comparison.
- Incorporate Portuguese customer review text using NLP.
- Develop an interactive prediction dashboard using Streamlit.
- Deploy the trained model as a web application.

## 👩‍💻 Author

**Geethapriya**

MSc Data Science | Machine Learning | Data Analytics

[GitHub Profile](https://github.com/Geethapriya44)
