# 📊 Customer Churn Prediction

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to churn. The project covers data preprocessing, exploratory data analysis, feature engineering, handling class imbalance, model comparison, hyperparameter tuning, evaluation, and deployment using Streamlit.

## 🚀 Live Demo

**Streamlit App:** 
https://customer-churn-prediction-o7qgc8k9nxw8qsrgdar2uc.streamlit.app/

**GitHub Repository:**
https://github.com/bunnyjampapuram-rock/customer-churn-prediction

---

## 🎯 Project Objective

Customer churn is a major business problem for subscription-based companies.

The objective of this project is to predict customers who are likely to leave the service so that businesses can take proactive retention actions.

The model focuses particularly on identifying churn customers, making **Recall and F1-score** important evaluation metrics.

---

## 🗂️ Dataset

The project uses a telecom customer churn dataset containing information about:

* Customer demographics
* Tenure
* Phone services
* Internet services
* Online security
* Online backup
* Device protection
* Technical support
* Streaming services
* Contract type
* Payment method
* Monthly charges
* Total charges
* Churn status

---

## 🔄 Machine Learning Workflow

```text
Raw Dataset
     ↓
Data Cleaning
     ↓
Exploratory Data Analysis
     ↓
Feature Engineering
     ↓
Categorical Encoding
     ↓
Train/Test Split
     ↓
Class Imbalance Handling
     ↓
Model Training
     ↓
Model Comparison
     ↓
XGBoost
     ↓
Hyperparameter Tuning
     ↓
Model Evaluation
     ↓
Streamlit Deployment
```

---

## 🧹 Data Preprocessing

The following preprocessing techniques were applied:

* Missing value handling
* Data type conversion
* Categorical variable encoding
* Binary feature encoding
* One-hot style feature creation
* Feature selection
* Train/test splitting
* Class imbalance analysis

The final model uses **40 numerical features**.

---

## ⚖️ Handling Class Imbalance

Customer churn is an imbalanced classification problem because the number of customers who do not churn is higher than the number of customers who churn.

To address this, the project experimented with techniques such as:

* Random Oversampling
* SMOTE
* Class weighting
* XGBoost `scale_pos_weight`

Different approaches were compared using metrics such as:

* Precision
* Recall
* F1-score
* ROC-AUC

The final XGBoost approach used class imbalance weighting.

---

## 🤖 Models Evaluated

Several machine learning approaches were experimented with:

* Logistic Regression
* Logistic Regression with SMOTE
* Random Forest
* XGBoost
* XGBoost with class imbalance weighting
* XGBoost hyperparameter tuning

XGBoost provided the strongest overall performance for the final project.

---

## ⚙️ Final XGBoost Model

The tuned model used the following parameters:

```text
n_estimators = 400
learning_rate = 0.01
max_depth = 5
min_child_weight = 1
subsample = 1.0
colsample_bytree = 0.8
```

Class imbalance was handled using:

```python
scale_pos_weight
```

---

## 📈 Model Performance

Final test-set performance:

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 75.59% |
| Precision |  52.7% |
| Recall    |  79.1% |
| F1-Score  |  0.632 |
| ROC-AUC   |  0.844 |

The model achieves approximately **79% recall for churn customers**, meaning it identifies a large proportion of customers who actually churn.

The ROC-AUC score of **0.844** indicates good overall discrimination between churn and non-churn customers.

---

## 🎚️ Threshold Analysis

Different probability thresholds were evaluated:

| Threshold | Precision |    Recall |        F1 |
| --------: | --------: | --------: | --------: |
|      0.20 |     0.383 |     0.955 |     0.547 |
|      0.30 |     0.435 |     0.909 |     0.589 |
|      0.40 |     0.478 |     0.845 |     0.611 |
|  **0.50** | **0.527** | **0.791** | **0.632** |
|      0.60 |     0.562 |     0.676 |     0.614 |
|      0.70 |     0.639 |     0.572 |     0.604 |

A threshold of **0.50** provided the highest F1-score among the tested thresholds.

---

## 🖥️ Streamlit Application

The project includes an interactive Streamlit web application.

Users can enter customer information such as:

* Gender
* Senior citizen status
* Partner/dependents
* Tenure
* Phone service
* Internet service
* Online security
* Online backup
* Device protection
* Technical support
* Streaming services
* Contract
* Payment method
* Monthly charges
* Total charges

The application returns:

```text
Churn / Stay Prediction
+
Churn Probability
+
Risk Level
```

---

## 💼 Business Use Case

The prediction can help businesses identify high-risk customers and take proactive retention actions.

For example:

```text
High Churn Probability
        ↓
Identify customer
        ↓
Retention Strategy
        ↓
Discount / Better Plan / Support
        ↓
Potentially Reduce Churn
```

Possible business actions include:

* Offering personalized retention offers
* Encouraging customers to switch to longer-term contracts
* Providing targeted customer support
* Reviewing pricing for high-risk customers
* Identifying customers with high churn probability for proactive outreach

---

## 🛠️ Technologies Used

### Programming

* Python

### Data Analysis

* Pandas
* NumPy

### Machine Learning

* Scikit-learn
* XGBoost
* Imbalanced-learn

### Visualization

* Matplotlib
* Seaborn

### Deployment

* Streamlit

### Model Serialization

* Joblib

### Version Control

* Git
* GitHub

---

## 📁 Project Structure

```text
customer-churn-prediction/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── model/
    └── churn_model.pkl
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/bunnyjampapuram-rock/customer-churn-prediction.git
```

### 2. Navigate to the project

```bash
cd customer-churn-prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📌 Key Learnings

Through this project, I worked with:

* End-to-end ML workflow
* Data preprocessing
* Categorical feature encoding
* Class imbalance
* SMOTE and class weighting
* Model comparison
* XGBoost
* Hyperparameter tuning
* Cross-validation
* Precision/Recall trade-offs
* F1-score optimization
* ROC-AUC evaluation
* Probability threshold analysis
* Model deployment with Streamlit
* Git and GitHub

---

## 👨‍💻 Author

**Bunny Jampapuram**

GitHub:
https://github.com/bunnyjampapuram-rock
