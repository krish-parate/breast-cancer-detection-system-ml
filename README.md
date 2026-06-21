Breast Cancer Detection System

Overview

The Breast Cancer Detection System is a Machine Learning-based web application that predicts whether a breast tumor is Benign (Non-Cancerous) or Malignant (Cancerous) using diagnostic medical features.

The project utilizes the Breast Cancer Wisconsin Dataset and provides real-time predictions through a user-friendly Streamlit interface.

Features

- Breast Cancer Prediction using Machine Learning
- Interactive Streamlit Web Application
- Real-Time Prediction Results
- User-Friendly Interface
- High Accuracy Classification

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib

Project Structure

Breast_Cancer_Detection/

├── app.py

├── train.py

├── predict.py

├── requirements.txt

├── README.md
├── model/

│ └── breast_cancer_model.pkl

└── data/

└── breast_cancer.csv

Installation

1. Clone the repository

git clone <repository_url>

2. Install dependencies

pip install -r requirements.txt

3. Train the model

python train.py

4. Run the Streamlit application

streamlit run app.py

Dataset

The project uses the Breast Cancer Wisconsin Dataset containing 30 diagnostic features used to classify tumors as Benign or Malignant.

Machine Learning Model

- Random Forest Classifier
- Train-Test Split
- Accuracy Evaluation

Future Improvements

- Enhanced User Interface
- Model Comparison
- Data Visualization Dashboard
- Cloud Deployment

Author

Krish Parate
