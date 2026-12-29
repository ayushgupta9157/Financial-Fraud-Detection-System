
# 💳 Financial Fraud Detection System

A Machine Learning-based web application designed to identify potentially fraudulent credit card transactions using a Random Forest Classifier.

The system allows users to upload transaction datasets in CSV format, analyze transactions, identify suspicious payments, visualize prediction results, and download detailed reports.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green)
![Flask](https://img.shields.io/badge/Backend-Flask-black)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20CSS%20JS-orange)
![Accuracy](https://img.shields.io/badge/Accuracy-99.95%25-brightgreen)

---

## 📌 Problem Statement

With the rapid growth of digital payments and online banking, financial fraud has become a significant challenge for financial institutions.

Traditional rule-based fraud detection systems may struggle to identify complex fraudulent patterns and suspicious transactions.

This project uses Machine Learning to analyze historical transaction patterns and classify transactions as normal or potentially fraudulent.

## 🎯 Project Objectives

- Identify potentially fraudulent credit card transactions.
- Analyze historical financial transaction data.
- Handle highly imbalanced datasets.
- Develop a user-friendly fraud detection application.
- Generate downloadable transaction analysis reports.
- Evaluate model performance using appropriate classification metrics.

---

## ✨ Key Features

- CSV-based transaction upload.
- Machine Learning-powered fraud detection.
- Random Forest classification.
- Transaction risk score generation.
- Normal and suspected fraud classification.
- Interactive transaction breakdown.
- Transaction summary dashboard.
- Downloadable CSV prediction report.
- Sample transaction dataset for testing.
- Input validation and error handling.
- Responsive web interface.

---

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Classifier |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Model Serialization | Joblib |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git and GitHub |

---

## 📊 Dataset Information

The project uses the publicly available **Credit Card Fraud Detection Dataset** from Kaggle.

The dataset contains transactions made by European credit cardholders in September 2013.

### Dataset Source

[Kaggle - Credit Card Fraud Detection Dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

### Dataset Overview

| Attribute | Value |
|-----------|-------|
| Total Transactions | 284,807 |
| Normal Transactions | 284,315 |
| Fraudulent Transactions | 492 |
| Input Features | 30 |
| Total Columns | 31 |
| Fraud Percentage | 0.1727% |
| Normal Percentage | 99.8273% |
| Dataset Type | Binary Classification |
| Dataset Size | Approximately 151 MB |

### Class Distribution

```mermaid
pie showData
    title Original Dataset Distribution
    "Normal Transactions" : 284315
    "Fraudulent Transactions" : 492
```

The dataset is highly imbalanced because fraudulent transactions represent less than 1% of all transactions.

### Dataset Features

| Feature | Description |
|---------|-------------|
| Time | Seconds elapsed since the first transaction |
| V1–V28 | Anonymized features obtained through PCA transformation |
| Amount | Transaction amount |
| Class | Target variable |

Target variable:

- `0` — Normal Transaction
- `1` — Fraudulent Transaction

The original feature identities are not disclosed for confidentiality reasons.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Upload Transaction CSV]
    C --> D[Flask Backend]
    D --> E[Input Validation]
    E --> F[Data Processing]
    F --> G[Trained Random Forest Model]
    G --> H[Generate Model Scores]
    H --> I[Transaction Classification]
    I --> J[Normal Transaction]
    I --> K[Suspected Fraud]
    J --> L[Prediction Results]
    K --> L
    L --> M[Transaction Dashboard]
    L --> N[Download CSV Report]

    style A fill:#2563eb,color:#fff
    style G fill:#7c3aed,color:#fff
    style J fill:#059669,color:#fff
    style K fill:#dc2626,color:#fff
    style M fill:#146b78,color:#fff
    style N fill:#146b78,color:#fff
```

The application follows a client-server architecture where the frontend communicates with the Flask backend through HTTP requests.

The backend processes uploaded transactions and uses the trained Machine Learning model to generate predictions.

---

## 🤖 Machine Learning Pipeline

```mermaid
flowchart TD
    A[Kaggle Credit Card Dataset] --> B[Data Loading]
    B --> C[Exploratory Data Analysis]
    C --> D[Data Cleaning]
    D --> E[Remove Missing Values]
    E --> F[Remove Duplicate Records]
    F --> G[Feature and Target Separation]
    G --> H[Stratified Train-Test Split]
    H --> I[80% Training Data]
    H --> J[20% Testing Data]
    I --> K[Random Forest Training]
    K --> L[Trained Model]
    L --> M[Model Evaluation]
    J --> M
    M --> N[Accuracy Precision Recall F1]
    M --> O[Confusion Matrix]
    L --> P[Save Model using Joblib]
    P --> Q[model.pkl]
    Q --> R[Flask Application]

    style A fill:#2563eb,color:#fff
    style K fill:#7c3aed,color:#fff
    style M fill:#d97706,color:#fff
    style Q fill:#059669,color:#fff
    style R fill:#146b78,color:#fff
```

### 1. Data Collection

The original credit card fraud detection dataset is downloaded from Kaggle.

### 2. Exploratory Data Analysis

The dataset is analyzed to understand:

- Dataset dimensions.
- Feature information.
- Missing values.
- Class distribution.
- Transaction patterns.
- Class imbalance.

### 3. Data Preprocessing

- Convert transaction features into numeric values.
- Remove missing values.
- Remove duplicate records.
- Validate finite numeric values.
- Separate input features and target variable.

After duplicate removal, the dataset contains 283,726 records.

### 4. Train-Test Split

The dataset is divided using a stratified train-test split.

| Dataset | Percentage | Records |
|---------|------------|---------|
| Training Data | 80% | 226,980 |
| Testing Data | 20% | 56,746 |

Stratification helps preserve the class distribution in both subsets.

### 5. Model Training

A Random Forest Classifier is trained using the training dataset.

### 6. Model Evaluation

The trained model is evaluated using unseen testing data.

### 7. Model Serialization

The trained model is saved using Joblib as `model.pkl`, allowing the Flask application to generate predictions without retraining the model.

---

## 🌳 Random Forest Classifier

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to generate a final prediction.

Instead of relying on a single decision tree, Random Forest aggregates predictions from multiple trees.

```mermaid
flowchart TD
    A[Input Transaction] --> B[Decision Tree 1]
    A --> C[Decision Tree 2]
    A --> D[Decision Tree 3]
    A --> E[Other Decision Trees]
    B --> F[Aggregate Tree Probabilities]
    C --> F
    D --> F
    E --> F
    F --> G[Classification Threshold]
    G --> H[Normal]
    G --> I[Suspected Fraud]

    style A fill:#2563eb,color:#fff
    style F fill:#7c3aed,color:#fff
    style H fill:#059669,color:#fff
    style I fill:#dc2626,color:#fff
```

### Why Random Forest?

- Handles complex and nonlinear relationships.
- Reduces overfitting compared with a single decision tree.
- Supports class weighting for imbalanced datasets.
- Does not require feature scaling.
- Supports probability-based classification.

### Model Hyperparameters

| Parameter | Value |
|-----------|-------|
| n_estimators | 60 |
| max_depth | 16 |
| class_weight | balanced |
| random_state | 42 |
| n_jobs | -1 |
| Classification Threshold | 0.50 |

The `class_weight='balanced'` parameter increases the relative importance of minority-class examples during training.

---

## 📈 Model Performance

The model was evaluated on 56,746 held-out transactions.

### Evaluation Metrics

| Metric | Score |
|--------|-------|
| Accuracy | 99.95% |
| Fraud Precision | 93.24% |
| Fraud Recall | 72.63% |
| Fraud F1-Score | 81.66% |
| Average Precision | 80.33% |
| Weighted F1-Score | 99.94% |

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|-------|-----------|--------|----------|---------|
| Normal | 99.95% | 99.99% | 99.97% | 56,651 |
| Fraud | 93.24% | 72.63% | 81.66% | 95 |

### Performance Visualization

```mermaid
xychart-beta
    title "Model Evaluation Metrics"
    x-axis ["Accuracy", "Precision", "Recall", "F1-Score", "Avg Precision"]
    y-axis "Score (%)" 0 --> 100
    bar [99.95, 93.24, 72.63, 81.66, 80.33]
```

### Confusion Matrix

| Actual / Predicted | Normal | Fraud |
|--------------------|--------|-------|
| Normal | 56,646 (TN) | 5 (FP) |
| Fraud | 26 (FN) | 69 (TP) |

```mermaid
flowchart TD
    A[56,746 Test Transactions]
    A --> B[56,651 Actual Normal]
    A --> C[95 Actual Fraud]
    B --> D[56,646 True Negatives]
    B --> E[5 False Positives]
    C --> F[69 True Positives]
    C --> G[26 False Negatives]

    style D fill:#059669,color:#fff
    style F fill:#059669,color:#fff
    style E fill:#dc2626,color:#fff
    style G fill:#dc2626,color:#fff
```

### Performance Interpretation

- **Accuracy:** 99.95% of all test transactions were classified correctly.
- **Precision:** 93.24% of transactions flagged as fraud were actually fraudulent.
- **Recall:** The model successfully identified 69 out of 95 fraudulent transactions.
- **F1-Score:** The balance between fraud precision and recall was 81.66%.
- **False Positives:** Only 5 normal transactions were incorrectly flagged.
- **False Negatives:** 26 fraudulent transactions were not detected.

Although the model achieves high accuracy, accuracy alone is not sufficient for evaluating fraud detection systems because the dataset is highly imbalanced.

Fraud recall, precision, F1-score and average precision provide more meaningful insights into the model's performance.

---

## ⚙️ Application Workflow

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant Flask
    participant Model

    User->>Frontend: Upload CSV File
    User->>Frontend: Click Detect Fraud
    Frontend->>Flask: POST /predict
    Flask->>Flask: Validate and Process Data
    Flask->>Model: Send Transaction Features
    Model-->>Flask: Return Model Scores
    Flask->>Flask: Classify Transactions
    Flask-->>Frontend: Return JSON Results
    Frontend-->>User: Display Prediction Dashboard
    User->>Frontend: Download Report
    Frontend-->>User: Generate CSV Report
```

### Prediction Process

1. The user uploads a CSV file.
2. The frontend sends the file to the Flask backend.
3. The backend validates the file and required features.
4. The trained Random Forest model generates fraud scores.
5. Transactions with a model score of 0.50 or above are flagged as suspected fraud.
6. The prediction results are displayed on the dashboard.
7. The user can download the complete prediction report.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Display the main application |
| GET | `/demo` | Download sample transaction CSV |
| POST | `/predict` | Analyze uploaded transactions |

### Example Prediction Response

```json
{
    "rows": [
        {
            "id": 1,
            "amount": 250.00,
            "risk": 2.50,
            "status": "Normal"
        },
        {
            "id": 2,
            "amount": 1500.00,
            "risk": 92.50,
            "status": "Suspected fraud"
        }
    ]
}
```

The above response is illustrative.

---

## 📁 Project Structure

```text
Financial-Fraud-Detection-System/
│
├── DataSet/
│   ├── creditcard.csv
│   └── sample_transactions.csv
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── model.pkl
├── notebook.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|------|-------------|
| notebook.ipynb | EDA, preprocessing, training and evaluation |
| model.pkl | Serialized Random Forest model |
| app.py | Flask backend and prediction API |
| index.html | Web application structure |
| style.css | Responsive user interface styling |
| script.js | API integration and result visualization |
| creditcard.csv | Original Kaggle training dataset |
| sample_transactions.csv | Sample transactions for testing |
| requirements.txt | Python dependencies |
| .gitignore | Excludes unnecessary and large files |
| README.md | Project documentation |

**Note:** The original `creditcard.csv` is not included in the GitHub repository because of its large file size. It can be downloaded separately from Kaggle.

---

## 🚀 Installation and Setup

### Prerequisites

- Python 3.12
- Git
- VS Code or another code editor

### Step 1: Clone the Repository

```bash
git clone https://github.com/ayushgupta9157/Financial-Fraud-Detection-System.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Financial-Fraud-Detection-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

On Windows, if multiple Python versions are installed:

```bash
py -3.12 -m pip install -r requirements.txt
```

### Step 4: Run the Flask Application

```bash
python app.py
```

Or on Windows:

```bash
py -3.12 app.py
```

### Step 5: Open the Application

Open the following URL in your browser:

```text
http://127.0.0.1:5002
```

The pretrained model is already included in the repository, so retraining is not required to run the application.

---

## 🧪 How to Test the Application

1. Start the Flask server.
2. Open the application in your browser.
3. Click **Download Sample CSV**.
4. Upload the downloaded CSV file.
5. Click **Detect Fraud**.
6. View the transaction summary and prediction results.
7. Download the generated prediction report.

The sample dataset contains 100 transactions selected from the held-out dataset, including 90 normal and 10 fraudulent examples before prediction.

The sample is intentionally enriched with fraud examples for demonstration and does not represent the original dataset's fraud rate.

### Supported CSV Format

The uploaded CSV must contain:

```text
Time, V1, V2, V3, ..., V28, Amount
```

- The `Class` column is optional.
- Maximum supported request size: 20 MB.
- Maximum transactions per upload: 50,000.
- All required feature values must be finite numbers.
- The dashboard displays up to 500 transaction rows.
- The downloaded report includes all analyzed transactions.

---

## 🔄 Retraining the Model

To retrain the Machine Learning model:

1. Download the original dataset from Kaggle.
2. Extract `creditcard.csv`.
3. Place the file inside the `DataSet` folder.
4. Open `notebook.ipynb`.
5. Run all notebook cells sequentially.

The notebook performs data analysis, preprocessing, model training and evaluation.

It generates an updated `model.pkl` and sample transaction CSV file.

---

## 🔐 Limitations

- The dataset is highly imbalanced.
- The model is trained on historical transactions from 2013.
- Some fraudulent transactions may remain undetected.
- The model requires the same feature format used during training.
- Model scores are not calibrated fraud probabilities.
- The application does not process live banking transactions.
- Performance on unseen real-world financial data may differ.
- A flagged transaction is not definitive proof of fraud.

This application is an academic prototype and should not be used as a standalone production banking security system.

---

## 🔮 Future Enhancements

- Real-time transaction monitoring.
- Integration with financial transaction APIs.
- Explainable AI using SHAP.
- Model drift detection and monitoring.
- Automated model retraining.
- Advanced fraud detection using XGBoost.
- Threshold optimization based on financial costs.
- Database integration.
- User authentication and role-based access.
- Email and SMS fraud alerts.
- Cloud deployment.

---

## 📚 Key Learning Outcomes

Through this project, the following concepts were explored:

- Exploratory Data Analysis.
- Data preprocessing.
- Imbalanced classification.
- Ensemble Machine Learning.
- Random Forest classification.
- Model evaluation and interpretation.
- Model serialization using Joblib.
- REST API development using Flask.
- Frontend and backend integration.
- CSV processing and report generation.
- End-to-end Machine Learning application development.

---

## 👨‍💻 Author

**Ayush Gupta**

B.Tech — Computer Science and Engineering  
Specialization: Artificial Intelligence and Machine Learning

GitHub: [ayushgupta9157](https://github.com/ayushgupta9157)

---

## 🙏 Acknowledgements

- Kaggle and the original dataset contributors.
- Scikit-learn.
- Flask.
- Pandas and NumPy.
- Matplotlib.

---

⭐ If you find this project useful, consider giving the repository a star.
