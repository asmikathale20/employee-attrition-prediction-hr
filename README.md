Student resources. Read PROJECT_GUIDE.md and DATA_DICTIONARY.md. Python3.10+; baseline uses standard library unless otherwise stated. Optional modeling packages are in requirements.txt. No instructor ZIP or image files supplied. Final modeling/analysis remains student work.
   # Employee Attrition Prediction for HR

## Project Overview
This project uses Machine Learning to analyze employee attrition patterns and predict employees who may be at risk of leaving an organization.

The system uses employee information, exploratory data analysis, classification algorithms and risk profiling to support data-driven HR decisions.

## Technologies Used
- Python 3.11
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Joblib
- ReportLab

## Dataset
The project uses a dataset containing 300 employee records and 15 columns.

The dataset includes:
- Age
- Department
- Job Role
- Distance From Home
- Education Field
- Job Satisfaction
- Monthly Income
- Number of Companies Worked
- Years at Company
- Years Since Last Promotion
- Overtime
- Attrition

The dataset is divided into:
- Training: 180 records
- Validation: 60 records
- Testing: 60 records

## Project Workflow
1. Python environment setup and library installation.
2. Dataset loading and inspection.
3. Data cleaning and preprocessing.
4. Exploratory Data Analysis.
5. Logistic Regression and Random Forest training.
6. Model evaluation and threshold comparison.
7. Feature importance analysis.
8. Employee attrition risk profiling.
9. Executive HR report generation.
10. Model saving and verification.

## Machine Learning Models
- Logistic Regression
- Random Forest Classifier

Random Forest was selected for preliminary final evaluation based on its validation performance.

## Final Model Performance
Test dataset results:

- Accuracy: 80%
- Precision: 11.11%
- Recall: 20%
- F1-score: 14.29%
- ROC-AUC: 0.68
- PR-AUC: 0.1762

The model has limitations in detecting employees who leave. Further improvements and validation are required.

## Project Deliverables
- employee_attrition_model.pkl
- employee_risk_profiles.csv
- employee_attrition_hr_report.pdf
- Jupyter Notebook containing the complete implementation.

## How to Run
1. Install Python 3.11.
2. Create and activate a virtual environment.
3. Install dependencies using:

   `pip install -r requirements.txt`

4. Open the Jupyter Notebook in VS Code.
5. Select the project's Python environment.
6. Run all notebook cells sequentially.

## Conclusion
This project demonstrates the application of Machine Learning in HR analytics. It identifies employee attrition patterns, estimates attrition risk and generates insights that can support employee retention planning.

**Note:** Predictions are experimental and should not be used as the sole basis for employment decisions.