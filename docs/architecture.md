# HealthML Studio – System Architecture

## 1. Project Overview

HealthML Studio is an educational healthcare machine-learning application developed as Project 2 during the Zidio internship.

The application demonstrates an end-to-end machine-learning workflow using Python, Streamlit, Scikit-learn and PostgreSQL.

It allows users to explore a synthetic healthcare-style dataset, view model evaluation results, generate illustrative predictions, and maintain prediction history.

**Important:** This application uses fictional, synthetically generated data. It is not clinically validated and must not be used for medical diagnosis, treatment, triage or real patient-care decisions.

## 2. High-Level Architecture

The application follows a modular architecture consisting of the presentation layer, application logic, machine-learning layer, data layer and cloud deployment infrastructure.

```mermaid
flowchart TD
    A[User / Administrator] --> B[Streamlit Web Application]
    B --> C[Authentication and User Management]
    B --> D[Dashboard and Analytics]
    B --> E[Prediction Lab]
    B --> F[Prediction History and PDF Reports]

    C --> G[(PostgreSQL Database)]
    F --> G

    E --> H[Input Validation and Preprocessing]
    H --> I[Trained SVM Model]
    I --> J[Synthetic Classification Result]

    K[Synthetic Dataset] --> L[Data Validation and Preprocessing]
    L --> M[Model Training and Evaluation]
    M --> I
    M --> N[Evaluation Metrics]

    N --> D

    B --> O[Streamlit Community Cloud]
    G --> P[Supabase PostgreSQL]
```

## 3. Technology Architecture

### A. Presentation Layer
- Streamlit – Interactive web application and dashboard.
- Python – Application development and business logic.
- Matplotlib / Seaborn – Data visualization.
- HTML and CSS – Dashboard presentation and styling where used.

### B. Machine Learning Layer
- Pandas – Dataset loading and manipulation.
- NumPy – Numerical operations.
- Scikit-learn – Model training, preprocessing and evaluation.
- Support Vector Machine (SVM) – Selected classification algorithm.
- Joblib – Saving and loading the trained model.

### C. Database Layer
- PostgreSQL – Persistent storage of application data.
- Supabase – Hosted PostgreSQL database platform.
- Psycopg – Python PostgreSQL database connectivity.

The database stores:
- User account information.
- Hashed passwords.
- User roles.
- Prediction history.
- Prediction input data and model results.

### D. Deployment Layer
- Git and GitHub – Version control and source-code hosting.
- Streamlit Community Cloud – Application hosting.
- Supabase – Managed PostgreSQL database.
- Streamlit Secrets – Secure database configuration.

## 4. Application Workflow

### Step 1: User Authentication
- Users can create an account.
- Registered users can sign in.
- Passwords are stored as password hashes.
- User roles support administrator and standard-user access.

### Step 2: Dashboard
The overview dashboard displays:
- Total synthetic dataset records.
- Number of input features.
- Number of target classes.
- Held-out test accuracy.
- Selected machine-learning algorithm.
- Model performance information.

### Step 3: Dataset Exploration
Users can explore the synthetic dataset and view:
- Target-class distribution.
- Training and testing dataset split.
- Dataset information and sample records.

### Step 4: Machine-Learning Prediction
- Users enter an illustrative synthetic profile.
- Input features are prepared for the trained model.
- The trained SVM classifier generates a synthetic classification result.
- The application displays the result with an educational disclaimer.

### Step 5: Prediction History and PDF Reports
- Prediction records are stored in PostgreSQL.
- Users can review their saved predictions.
- Users can download individual PDF reports.
- Prediction history can be exported as CSV.

### Step 6: Administration
Administrators can access user-management and application-activity information through the dashboard.

## 5. Machine-Learning Workflow

```mermaid
flowchart TD
    A[Synthetic Healthcare Dataset] --> B[Data Validation]
    B --> C[Preprocessing]
    C --> D[Training and Testing Split]
    D --> E[Compare Classification Algorithms]
    E --> F[Model Evaluation]
    F --> G[Select Best Validation Model]
    G --> H[Save Model Using Joblib]
    H --> I[Load Model in Streamlit]
    I --> J[Generate Educational Predictions]
```

The project uses a synthetic dataset containing:

- 5,000 records.
- 46 model input features.
- 12 simulated target classes.
- 4,000 training records.
- 1,000 testing records.

The selected model is Support Vector Machine (SVM).

Reported held-out synthetic test accuracy: **95.00%**.

Reported macro F1-score: **94.99%**.

These metrics measure performance on the simulated dataset only and do not represent clinical accuracy.

## 6. Database Architecture

The application uses Supabase-hosted PostgreSQL.

Main database tables:

### users
Stores user account information.

| Column | Purpose |
|---|---|
| id | Unique user identifier |
| username | User login name |
| email | User email address |
| password_hash | Hashed password |
| role | User role |
| created_at | Account creation timestamp |

### prediction_history
Stores educational prediction records.

| Column | Purpose |
|---|---|
| id | Unique prediction identifier |
| username | Associated username |
| created_at | Prediction timestamp |
| input_json | Synthetic input features |
| predicted_class | Predicted synthetic class |
| model_name | Model used |
| top_scores_json | Model output scores |

## 7. Security and Configuration

- Passwords are hashed before database storage.
- Database credentials are maintained using Streamlit Secrets.
- Local secrets are excluded from Git using `.gitignore`.
- User prediction history is filtered by username.
- Administrator access is separated from standard-user access.

Never commit database passwords, connection strings, API keys or other secrets to GitHub.

## 8. Deployment Architecture

The application is deployed using Streamlit Community Cloud.

GitHub repository:

https://github.com/noormohammad161996-cloud/healthml-studio

Live application:

https://healthml-studiogit-b9vfmgl4zmbuaup4jwtudc.streamlit.app

Database platform:

https://supabase.com/

The deployed Streamlit application connects to the hosted PostgreSQL database through a securely configured database connection string.

## 9. Future Enhancements

- Add automated model retraining.
- Introduce model monitoring and performance tracking.
- Improve automated testing and CI/CD workflows.
- Add role-based permissions and audit logging.
- Improve application observability and error handling.
- Add further educational machine-learning experiments.

## 10. Project Disclaimer

HealthML Studio is an educational machine-learning prototype. All included healthcare-style records are fictional and synthetic. Model predictions are illustrative classifications and must never be used for real medical decisions.