
# 💳 Financial Fraud Detection System

A Machine Learning-based web application that detects potentially fraudulent credit card transactions using a Random Forest Classifier.

The application allows users to upload transaction data, identify suspicious payments, visualize prediction results, and download detailed transaction reports.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Backend-Flask-black)
![Scikit-learn](https://img.shields.io/badge/ML-Scikit--learn-orange)
![Random Forest](https://img.shields.io/badge/Algorithm-Random%20Forest-green)
![Accuracy](https://img.shields.io/badge/Accuracy-99.95%25-brightgreen)
![JavaScript](https://img.shields.io/badge/Frontend-JavaScript-yellow)

---

## 📌 Project Overview

With the rapid growth of digital payments and online banking, financial fraud has become a major challenge for financial institutions.

Traditional rule-based fraud detection systems may struggle to identify complex and evolving fraudulent transaction patterns.

This project uses Machine Learning to learn patterns from historical credit card transactions and classify new transactions as normal or potentially fraudulent.

The trained model is integrated with a Flask backend and a responsive web interface, providing an end-to-end Machine Learning application.

## 🎯 Project Objectives

- Detect potentially fraudulent financial transactions.
- Analyze historical credit card transaction data.
- Handle highly imbalanced classification datasets.
- Evaluate Machine Learning model performance.
- Develop a simple and responsive web application.
- Generate downloadable transaction analysis reports.

---

## ✨ Key Features

- CSV file upload.
- Machine Learning-based fraud detection.
- Random Forest classification.
- Transaction risk score generation.
- Normal and suspected fraud classification.
- Transaction summary dashboard.
- Visual transaction breakdown.
- Downloadable CSV reports.
- Sample transaction dataset for testing.
- Input validation and error handling.
- Responsive user interface.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Classifier |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Model Serialization | Joblib |
| Development Tools | Jupyter Notebook, VS Code |
| Version Control | Git and GitHub |

---

## 📊 Dataset Information

The project uses the publicly available **Credit Card Fraud Detection Dataset** from Kaggle.

The dataset contains credit card transactions made by European cardholders during September 2013.

### Dataset Source

[Download Credit Card Fraud Detection Dataset from Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

### Dataset Overview

| Attribute | Value |
|---|---:|
| Total Transactions | 284,807 |
| Normal Transactions | 284,315 |
| Fraudulent Transactions | 492 |
| Input Features | 30 |
| Total Columns | 31 |
| Normal Transactions Percentage | 99.8273% |
| Fraudulent Transactions Percentage | 0.1727% |
| Dataset Size | Approximately 151 MB |
| Classification Type | Binary Classification |

### Dataset Distribution

```mermaid
pie showData
    title Credit Card Transaction Distribution
    "Normal Transactions" : 284315
    "Fraudulent Transactions" : 492
```

The dataset is highly imbalanced because fraudulent transactions represent less than 1% of the total transactions.

### Dataset Features

| Feature | Description |
|---|---|
| Time | Seconds elapsed since the first transaction |
| V1 to V28 | Anonymized numerical features obtained through PCA |
| Amount | Transaction amount |
| Class | Target variable indicating transaction type |

### Target Variable

- **Class 0:** Normal transaction.
- **Class 1:** Fraudulent transaction.

The original identities of features V1 to V28 are not disclosed for confidentiality reasons.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User"] --> B["Web Interface"]
    B --> C["Upload Transaction CSV"]
    C --> D["Flask Backend"]
    D --> E["Input Validation"]
    E --> F["Data Processing"]
    F --> G["Random Forest Model"]
    G --> H["Generate Fraud Scores"]
    H --> I{"Transaction Classification"}
    I --> J["Normal Transaction"]
    I --> K["Suspected Fraud"]
    J --> L["Prediction Results"]
    K --> L
    L --> M["Transaction Dashboard"]
    L --> N["Download CSV Report"]
    style A fill:#2563eb,color:#ffffff
    style G fill:#7c3aed,color:#ffffff
    style J fill:#059669,color:#ffffff
    style K fill:#dc2626,color:#ffffff
    style M fill:#146b78,color:#ffffff
    style N fill:#146b78,color:#ffffff
```

The application follows a client-server architecture.

The frontend collects transaction data from the user and sends it to the Flask backend. The backend validates the data, loads the trained Machine Learning model, generates predictions, and returns the results to the frontend.

---

## 🤖 Machine Learning Pipeline

```mermaid
flowchart TD
    A["Kaggle Dataset"] --> B["Data Loading"]
    B --> C["Exploratory Data Analysis"]
    C --> D["Data Cleaning and Preprocessing"]
    D --> E["Feature and Target Separation"]
    E --> F["Stratified Train-Test Split"]
    F --> G["Training Dataset"]
    F --> H["Testing Dataset"]
    G --> I["Random Forest Training"]
    I --> J["Trained Model"]
    J --> K["Model Evaluation"]
    H --> K
    K --> L["Evaluation Metrics"]
    K --> M["Confusion Matrix"]
    J --> N["Model Serialization"]
    N --> O["model.pkl"]
    O --> P["Flask Application"]
    style A fill:#2563eb,color:#ffffff
    style I fill:#7c3aed,color:#ffffff
    style K fill:#d97706,color:#ffffff
    style O fill:#059669,color:#ffffff
    style P fill:#146b78,color:#ffffff
```

### 1. Data Collection

The original credit card fraud detection dataset is downloaded from Kaggle.

### 2. Exploratory Data Analysis

Exploratory Data Analysis is performed to understand the dataset and identify important characteristics.

- Dataset dimensions.
- Feature information.
- Missing values.
- Duplicate records.
- Transaction distribution.
- Class imbalance.

### 3. Data Preprocessing

The dataset is prepared for Machine Learning by cleaning records, validating numerical features, and separating the input features from the target variable.

### 4. Train-Test Split

The dataset is divided into training and testing subsets using a stratified split.

| Dataset | Percentage | Records |
|---|---:|---:|
| Training Data | 80% | 226,980 |
| Testing Data | 20% | 56,746 |
| Total Processed Records | 100% | 283,726 |

Stratification helps preserve the class distribution in the training and testing datasets.

### 5. Model Training

A Random Forest Classifier is trained using historical transaction data.

### 6. Model Evaluation

The trained model is evaluated using held-out testing data to measure its classification performance.

### 7. Model Serialization

The trained model is saved using Joblib as `model.pkl`.

This allows the Flask application to generate predictions without training the model every time the server starts.

---

## 🌳 Random Forest Classifier

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to generate a final prediction.

Instead of relying on a single decision tree, Random Forest aggregates predictions from multiple trees to improve classification performance.

### Random Forest Working

```mermaid
flowchart TD
    A["Input Transaction"] --> B["Decision Tree 1"]
    A --> C["Decision Tree 2"]
    A --> D["Decision Tree 3"]
    A --> E["Other Decision Trees"]
    B --> F["Aggregate Tree Probabilities"]
    C --> F
    D --> F
    E --> F
    F --> G{"Classification Threshold"}
    G --> H["Normal Transaction"]
    G --> I["Suspected Fraud"]
    style A fill:#2563eb,color:#ffffff
    style F fill:#7c3aed,color:#ffffff
    style H fill:#059669,color:#ffffff
    style I fill:#dc2626,color:#ffffff
```

### Why Random Forest?

- Handles complex and nonlinear relationships.
- Reduces overfitting compared with a single decision tree.
- Supports class weighting for imbalanced datasets.
- Does not require feature scaling.
- Supports probability-based classification.
- Provides an effective baseline for fraud detection.

The application uses a classification threshold of 0.50 to identify potentially fraudulent transactions.

---

## 📈 Model Performance

The trained Random Forest model was evaluated on **56,746 held-out transactions**.

### Evaluation Metrics

| Metric | Score |
|---|---:|
| Accuracy | 99.95% |
| Fraud Precision | 93.24% |
| Fraud Recall | 72.63% |
| Fraud F1-Score | 81.66% |

### Performance Visualization

```mermaid
flowchart TD
    A["Random Forest Performance"]
    A --> B["Accuracy: 99.95%"]
    A --> C["Precision: 93.24%"]
    A --> D["Recall: 72.63%"]
    A --> E["F1-Score: 81.66%"]
    style A fill:#142c46,color:#ffffff
    style B fill:#059669,color:#ffffff
    style C fill:#2563eb,color:#ffffff
    style D fill:#d97706,color:#ffffff
    style E fill:#7c3aed,color:#ffffff
```

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| Normal | 99.95% | 99.99% | 99.97% | 56,651 |
| Fraud | 93.24% | 72.63% | 81.66% | 95 |

### Confusion Matrix

| Actual / Predicted | Normal | Fraud |
|---|---:|---:|
| Normal | 56,646 | 5 |
| Fraud | 26 | 69 |

### Confusion Matrix Visualization

```mermaid
flowchart TD
    A["56,746 Test Transactions"]
    A --> B["56,651 Actual Normal"]
    A --> C["95 Actual Fraud"]
    B --> D["56,646 True Negatives"]
    B --> E["5 False Positives"]
    C --> F["69 True Positives"]
    C --> G["26 False Negatives"]
    style A fill:#142c46,color:#ffffff
    style D fill:#059669,color:#ffffff
    style F fill:#059669,color:#ffffff
    style E fill:#dc2626,color:#ffffff
    style G fill:#dc2626,color:#ffffff
```

### Performance Interpretation

- **Accuracy:** The model correctly classified approximately 99.95% of all test transactions.
- **Precision:** Approximately 93.24% of transactions flagged as fraudulent were actually fraudulent.
- **Recall:** The model successfully detected 69 out of 95 fraudulent transactions.
- **F1-Score:** The balance between fraud precision and recall was 81.66%.
- **True Negatives:** 56,646 normal transactions were correctly classified.
- **False Positives:** 5 normal transactions were incorrectly flagged.
- **True Positives:** 69 fraudulent transactions were correctly detected.
- **False Negatives:** 26 fraudulent transactions were not detected.

### Why Accuracy Alone Is Not Sufficient

The dataset is highly imbalanced. A model that classifies every test transaction as normal would still achieve approximately 99.83% accuracy while detecting no fraud.

Therefore, precision, recall, F1-score, and the confusion matrix are important metrics for evaluating fraud detection performance.

The current model demonstrates strong precision, while improving fraud recall remains an important area for future development.

---

## ⚙️ Application Workflow

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant Flask
    participant Model

    User->>Frontend: Upload CSV file
    User->>Frontend: Click Detect Fraud
    Frontend->>Flask: POST /predict
    Flask->>Flask: Validate transaction data
    Flask->>Model: Send input features
    Model-->>Flask: Return fraud scores
    Flask->>Flask: Classify transactions
    Flask-->>Frontend: Return JSON results
    Frontend-->>User: Display transaction dashboard
    User->>Frontend: Download report
    Frontend-->>User: Generate CSV report
```

### Prediction Process

1. The user uploads a transaction CSV file.
2. The frontend sends the uploaded file to the Flask backend.
3. The backend validates the required transaction features.
4. The trained Random Forest model generates fraud scores.
5. Transactions with scores of 0.50 or above are flagged as suspected fraud.
6. The frontend displays the transaction summary and individual results.
7. The user can download the prediction report.

---

## 🖥️ Application Interface

The application provides a simple and responsive interface containing the following sections.

### Transaction Upload

- Select a transaction CSV file.
- Download a sample transaction dataset.
- Submit transactions for fraud detection.

### Transaction Summary

- Total number of transactions.
- Number of normal transactions.
- Number of suspected fraudulent transactions.

### Transaction Breakdown

A visual representation of normal and suspected fraudulent transactions.

### Transaction Results

A detailed table containing:

- Transaction ID.
- Transaction amount.
- Model risk score.
- Predicted transaction status.

### Download Report

Users can download the analyzed transaction results in CSV format.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Display the main application |
| GET | `/demo` | Download sample transaction CSV |
| POST | `/predict` | Analyze uploaded transactions |

### Example API Response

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

The above JSON response is an illustrative example of the prediction output.

---

## 📁 Project Structure

```text
Financial-Fraud-Detection-System/
│
├── DataSet/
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
|---|---|
| `notebook.ipynb` | EDA, preprocessing, training and evaluation |
| `model.pkl` | Serialized Random Forest model |
| `app.py` | Flask backend and prediction API |
| `index.html` | Web application structure |
| `style.css` | User interface styling |
| `script.js` | API integration and result visualization |
| `sample_transactions.csv` | Sample transactions for testing |
| `requirements.txt` | Required Python dependencies |
| `.gitignore` | Excludes unnecessary and large files |
| `README.md` | Project documentation |

**Note:** The original `creditcard.csv` dataset is not included in the GitHub repository because of its large file size. It can be downloaded separately from Kaggle and placed inside the `DataSet` folder for model retraining.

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

For Windows users with multiple Python versions:

```bash
py -3.12 -m pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

Alternatively, on Windows:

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
6. View the transaction summary.
7. Analyze individual transaction results.
8. Download the generated prediction report.

The sample dataset is intended for demonstration and testing. Its fraud distribution should not be treated as representative of real-world transaction fraud rates.

### Supported CSV Format

The uploaded CSV file must contain the following features:

```text
Time, V1, V2, V3, ..., V28, Amount
```

### Upload Requirements

- Supported file format: CSV.
- Maximum request size: 20 MB.
- Maximum transactions per upload: 50,000.
- All required features must contain finite numerical values.
- The `Class` column is optional.
- The input data must follow the Kaggle dataset feature format.

---

## 🔄 Model Retraining

To retrain the Machine Learning model:

1. Download the original dataset from Kaggle.
2. Extract the `creditcard.csv` file.
3. Place the dataset inside the `DataSet` folder.
4. Open `notebook.ipynb` using Jupyter Notebook or VS Code.
5. Run all notebook cells sequentially.

The notebook performs data analysis, preprocessing, model training, and evaluation.

After training, the updated model is saved as `model.pkl`.

---

## 🔐 Project Limitations

- The dataset is highly imbalanced.
- The model is trained on historical transactions from 2013.
- Some fraudulent transactions may remain undetected.
- The model requires the same feature format used during training.
- Model risk scores are not calibrated fraud probabilities.
- The application does not process live banking transactions.
- Performance on real-world financial data may differ from the reported test results.
- A flagged transaction is not definitive proof of fraud.

**Disclaimer:** This project is an academic prototype developed for educational and research purposes. It should not be used as a standalone production banking security system. Do not upload confidential banking information.

---

## 🔮 Future Enhancements

- Real-time financial transaction monitoring.
- Integration with financial transaction APIs.
- Explainable AI using SHAP.
- Model drift detection and monitoring.
- Automated model retraining.
- Advanced fraud detection using XGBoost.
- Classification threshold optimization.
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

[GitHub Profile](https://github.com/ayushgupta9157)

---

## 🙏 Acknowledgements

- Kaggle and the original dataset contributors.
- Scikit-learn.
- Flask.
- Pandas.
- NumPy.
- Matplotlib.

---

⭐ If you find this project useful, consider giving the repository a star.
