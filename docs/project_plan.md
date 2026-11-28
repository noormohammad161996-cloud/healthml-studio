# HealthML Studio – Project Development Plan

## 1. Project Information

| Item | Details |
|---|---|
| Project Name | HealthML Studio |
| Internship | Zidio Internship |
| Project Number | Project 2 |
| Project Type | Healthcare Machine Learning Dashboard |
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Machine Learning | Scikit-learn |
| Database | PostgreSQL |
| Database Hosting | Supabase |
| Deployment | Streamlit Community Cloud |
| Version Control | Git and GitHub |

## 2. Project Objective

The objective is to develop an interactive educational healthcare machine-learning dashboard that demonstrates dataset exploration, machine-learning model development, model evaluation, illustrative predictions and database integration.

The project uses synthetic data and is intended for learning and demonstration purposes only.

## 3. Development Phases

### Phase 1 – Project Planning and Environment Setup
- Define project objectives and scope.
- Create the project directory structure.
- Set up Python virtual environment.
- Install required Python libraries.
- Configure Git and GitHub repository.

**Deliverable:** Initial project structure and development environment.

### Phase 2 – Dataset Preparation
- Generate or prepare the synthetic healthcare dataset.
- Review dataset columns and target labels.
- Perform data validation.
- Separate training and testing datasets.
- Explore feature and target-class distributions.

**Deliverable:** Synthetic dataset and data exploration notebook.

### Phase 3 – Machine-Learning Development
- Perform preprocessing.
- Compare classification algorithms.
- Train and evaluate candidate models.
- Select the best-performing model using validation performance.
- Evaluate the selected model on held-out test data.
- Save the trained model using Joblib.

**Deliverable:** Trained classification model and evaluation metrics.

### Phase 4 – Streamlit Dashboard Development
- Develop the application interface.
- Build the overview dashboard.
- Implement model analytics.
- Create the Prediction Lab.
- Display synthetic classification results.
- Develop the dataset explorer.
- Add project information and disclaimers.

**Deliverable:** Interactive Streamlit dashboard.

### Phase 5 – Authentication and Database Integration
- Implement user registration.
- Implement user login.
- Add password hashing.
- Create user-management functionality.
- Configure PostgreSQL.
- Connect the application to Supabase.
- Store prediction history.
- Add PDF and CSV report downloads.

**Deliverable:** Application with authentication and persistent database storage.

### Phase 6 – Testing and Validation
- Test user registration and login.
- Verify database connectivity.
- Test prediction functionality.
- Validate prediction-history storage.
- Test PDF and CSV downloads.
- Review dashboard functionality.
- Verify deployment configuration.

**Deliverable:** Tested application.

### Phase 7 – Deployment and Documentation
- Maintain the project in GitHub.
- Configure Streamlit Community Cloud.
- Configure deployment secrets.
- Deploy the application.
- Verify the live application.
- Prepare README and technical documentation.
- Capture application screenshots.

**Deliverable:** Live application and project documentation.

## 4. Project Deliverables

1. Synthetic healthcare-style dataset.
2. Data exploration notebook.
3. Data validation and preprocessing modules.
4. Trained SVM classification model.
5. Model evaluation metrics.
6. Streamlit dashboard.
7. User registration and authentication.
8. PostgreSQL database integration.
9. Prediction-history management.
10. PDF and CSV report generation.
11. GitHub source-code repository.
12. Streamlit Cloud deployment.
13. Technical documentation and screenshots.

## 5. Tools and Technologies

| Category | Technology |
|---|---|
| Programming | Python |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Visualization | Matplotlib, Seaborn |
| Database | PostgreSQL |
| Database Hosting | Supabase |
| Database Driver | Psycopg |
| PDF Reports | ReportLab |
| Development Environment | VS Code, Ubuntu / WSL |
| Version Control | Git |
| Code Hosting | GitHub |
| Deployment | Streamlit Community Cloud |

## 6. Project Folder Structure

```text
healthcare_ml_project/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   └── reference/
│
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.csv
│   ├── project_plan.md
│   └── screenshots/
│
├── models/
│   └── healthcare_condition_model.joblib
│
├── notebooks/
│   └── 01_healthcare_eda.ipynb
│
├── outputs/
│   └── evaluation_metrics.json
│
├── src/
│   ├── config.py
│   ├── data_validation.py
│   ├── predict.py
│   ├── preprocessing.py
│   ├── recommendation.py
│   └── train.py
│
└── tests/
    └── test_data.py
```

## 7. Project Success Criteria

The project is considered successfully implemented when:

- The application launches without errors.
- Users can register and sign in.
- The dashboard displays model and dataset information.
- The trained model generates illustrative classifications.
- Prediction records are saved in PostgreSQL.
- Users can view their prediction history.
- PDF and CSV exports work correctly.
- The application is accessible through its deployed URL.
- Project documentation is available in GitHub.

## 8. Future Scope

- Add CI/CD automation.
- Introduce automated model retraining.
- Add model monitoring and logging.
- Improve test coverage.
- Implement enhanced database auditing.
- Extend the dashboard with additional educational ML experiments.

## 9. Project Author

**Noor Mohammad**

Zidio Internship – Project 2  
HealthML Studio – Educational Healthcare Machine-Learning Dashboard

GitHub: https://github.com/noormohammad161996-cloud/healthml-studio

Live Application: https://healthml-studiogit-b9vfmgl4zmbuaup4jwtudc.streamlit.app