# HealthML Studio

**An educational healthcare machine-learning dashboard built with
Python, Streamlit, Scikit-learn and PostgreSQL.**

[![Live
App](https://img.shields.io/badge/Live%20App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Database](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)

**Live application:**
https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app\
**GitHub repository:**
https://github.com/noormohammad161996-cloud/healthml-studio

> \[!CAUTION\] **Synthetic data and educational prototype only.** This
> project uses fictional, artificially generated data. It is not
> clinically validated and must not be used for diagnosis, treatment,
> triage, medicine selection, dosage advice, or real patient-care
> decisions. The model metrics describe performance on a simulated
> dataset only and do not represent clinical accuracy.

------------------------------------------------------------------------

## 1. Project overview

HealthML Studio is an interactive machine-learning application that
demonstrates a complete educational ML workflow using a fictional
healthcare-style dataset. Users can explore the dataset, review model
evaluation information, enter illustrative profile and symptom features,
view a synthetic class prediction, and download a PDF report.

The application also includes account registration and sign-in,
administrator user-management views, and per-user prediction history.
PostgreSQL hosted by Supabase stores user and prediction records for the
deployed application.

## 2. Live application

Open the deployed application:

**[Launch HealthML
Studio](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)**

Create an account or sign in to explore the dashboard. Use
fictional/demo information only. Do not enter personal or patient
information.

## 3. Screenshots

The screenshots below were captured from the deployed Streamlit
application and the Supabase project dashboard. The matching image files
are provided in the companion screenshots ZIP under
`docs/screenshots/`.

### Overview dashboard

![HealthML Studio overview dashboard](docs/screenshots/01_overview.png)

The overview displays key project indicators: 5,000 synthetic records,
46 features, 12 target classes and 95.00% held-out synthetic test
accuracy. The model information panel identifies SVM as the selected
algorithm and shows a macro F1 score of 94.99% and weighted F1 score of
95.00%.

### Dataset exploration and distribution

![Synthetic target class
distribution](docs/screenshots/02_dataset_class_distribution.png)

![Training and testing dataset
split](docs/screenshots/03_dataset_split.png)

The supplied screenshots show the distribution of the 12 simulated
target classes and the dataset split: 4,000 training records and 1,000
testing records.

### Prediction lab and result

![Prediction Lab input form](docs/screenshots/04_prediction_lab.png)

![Synthetic prediction
output](docs/screenshots/05_prediction_output.png)

The Prediction Lab accepts illustrative inputs such as age, gender,
blood-pressure category, cholesterol category, medical-history category,
symptom duration and selected symptoms. The output is explicitly
labelled as a synthetic model classification, not a medical diagnosis.

### PDF report and prediction history

![Educational PDF prediction report](docs/screenshots/06_pdf_report.png)

![Prediction history
dashboard](docs/screenshots/07_prediction_history.png)

Users can download an educational PDF report and review saved
predictions associated with their signed-in account. The captured
history screenshot shows four saved prediction records at the time it
was taken.


### Deployed Streamlit application management

![Streamlit Community Cloud app list](docs/screenshots/09_streamlit_cloud_apps.png)

The Streamlit Community Cloud account shows HealthML Studio deployed
from the `main` branch with `app.py` as its entry point. The same account
also contains other Streamlit applications.

### Supabase project and database

![Supabase organization projects](docs/screenshots/10_supabase_projects.png)

![HealthML Studio Supabase project overview](docs/screenshots/11_supabase_project_overview.png)

The Supabase organization contains the `healthml-studio` project. The
project overview screenshot shows its status as **Healthy**, its compute
size as **Nano**, and its region as **Northeast Asia (Tokyo)**. The
dashboard also displays the database project URL. Database credentials
and connection strings are intentionally not included in this
repository or README.

### Supabase database activity

![Supabase project request metrics](docs/screenshots/12_supabase_request_metrics.png)

The captured Supabase dashboard showed 66 total requests and a 100%
success rate for the selected last-60-minutes view, with zero displayed
Postgres warnings and errors at the time of capture. These are
time-specific dashboard readings and will change as the project is used.

> **Screenshot note:** These screenshots represent the application and
> cloud dashboards at the time of capture. Prediction history, request
> counts, usage figures and resource metrics can change over time.

------------------------------------------------------------------------

## 4. Main features

-   **Authentication:** user registration and sign-in.
-   **Administrator view:** user-management and signup/activity
    information.
-   **Overview dashboard:** dataset size, feature count, target classes
    and model metrics.
-   **Analytics:** model evaluation and visual performance information.
-   **Prediction Lab:** interactive synthetic profile and symptom
    inputs.
-   **Prediction output:** displays the predicted synthetic class with
    an educational-use warning.
-   **Prediction history:** stores and displays predictions for the
    signed-in username.
-   **PDF reports:** generates downloadable educational prediction
    reports.
-   **CSV export:** allows users to download their prediction history.
-   **Dataset Explorer:** explores the synthetic dataset.
-   **PostgreSQL persistence:** stores user accounts and prediction
    history in Supabase PostgreSQL.

## 5. Dataset

The project includes a fictional synthetic dataset containing **5,000
rows**, **46 model input features** and **12 simulated target classes**.

  Dataset split        Records
  ------------------ ---------
  Training dataset       4,000
  Testing dataset        1,000
  Total                  5,000

The repository includes the full synthetic dataset and separate training
and testing CSV files under `data/raw/`.

The target labels are simulated categories such as flu-like illness,
common cold, migraine-like symptoms, asthma-like symptoms, anemia-like
symptoms, dermatitis-like symptoms, UTI-like symptoms, arthritis-like
symptoms, hypertension-risk pattern, type-2-diabetes-risk pattern,
gastroenteritis-like and allergic-rhinitis. These are **not clinical
labels derived from real patient records**.

## 6. Machine-learning model and evaluation

The selected algorithm shown in the deployed dashboard is **Support
Vector Machine (SVM)**.

  Metric                               Displayed result
  ---------------------------------- ------------------
  Held-out synthetic test accuracy               95.00%
  Macro F1 score                                 94.99%
  Weighted F1 score                              95.00%

The model was selected using validation performance during training.
These scores measure how well the model learned patterns in this
particular simulated dataset. They do not establish medical or clinical
performance.

The trained model artifact and evaluation output are stored in `models/`
and `outputs/` respectively.

## 7. Technology stack

  Area                       Technology
  -------------------------- ----------------
  Programming language       Python
  Interactive application    Streamlit
  Data processing            Pandas, NumPy
  Machine learning           Scikit-learn
  Model persistence          Joblib
  Visualisation              Matplotlib
  Database                   PostgreSQL
  Managed database hosting   Supabase
  PostgreSQL driver          Psycopg
  PDF generation             ReportLab
  Source control             Git and GitHub
  Development environment    Ubuntu on WSL

## 8. High-level architecture

``` text
                 User / Administrator
                          |
                          v
                Streamlit Web Application
                          |
          +---------------+----------------+
          |               |                |
          v               v                v
    Authentication   Prediction Lab    Dashboard / Analytics
          |               |
          |               v
          |        Input preprocessing
          |               |
          |               v
          |       Trained SVM model
          |               |
          |               v
          |       Synthetic class output
          |               |
          |         +-----+------+
          |         |            |
          v         v            v
       PostgreSQL  Prediction   PDF report
       (Supabase)   history     generation
          |
          v
     Users and prediction records
```

This is a high-level logical view of the application. The model is
loaded by the Streamlit app; PostgreSQL is used for account and
prediction persistence.

## 9. Repository structure

``` text
healthml-studio/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── raw/
│   │   ├── healthcare_synthetic_full.csv
│   │   ├── healthcare_synthetic_train.csv
│   │   └── healthcare_synthetic_test.csv
│   ├── reference/
│   └── README.md
├── docs/
│   ├── architecture.md
│   ├── data_dictionary.csv
│   ├── project_plan.md
│   └── screenshots/
├── models/
│   └── healthcare_condition_model.joblib
├── notebooks/
│   └── 01_healthcare_eda.ipynb
├── outputs/
│   └── evaluation_metrics.json
├── src/
│   ├── config.py
│   ├── data_validation.py
│   ├── predict.py
│   ├── preprocessing.py
│   ├── recommendation.py
│   └── train.py
└── tests/
    └── test_data.py
```

Local-only files such as `.venv/`, `.streamlit/secrets.toml`, `.env` and
`outputs/users.db` should not be committed. The deployed application
uses the configured PostgreSQL database rather than relying on a local
SQLite database file.

## 10. Run locally

### Prerequisites

-   Python 3.12 or a compatible Python version
-   Git
-   A PostgreSQL database and connection URL if you want to run the
    PostgreSQL-backed authentication and history features

### Clone the repository

``` bash
git clone https://github.com/noormohammad161996-cloud/healthml-studio.git
cd healthml-studio
```

### Create and activate a virtual environment

Ubuntu / WSL:

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Configure database credentials

Create `.streamlit/secrets.toml` locally:

``` toml
DATABASE_URL = "YOUR_POSTGRESQL_CONNECTION_STRING"
```

Use your own Supabase PostgreSQL connection string. Keep this file
private and never commit it to GitHub. The repository's `.gitignore`
should exclude `.streamlit/secrets.toml`.

### Start the application

``` bash
streamlit run app.py
```

Open the local URL printed by Streamlit, normally
`http://localhost:8501`.

## 11. Deployment

The application is deployed using **Streamlit Community Cloud**,
connected to the GitHub repository.

Deployment configuration:

-   Repository: `noormohammad161996-cloud/healthml-studio`
-   Main branch: `main`
-   Main application file: `app.py`
-   Database: Supabase PostgreSQL
-   Secret name required by the app: `DATABASE_URL`

To deploy your own copy:

1.  Fork or clone the GitHub repository.
2.  Open Streamlit Community Cloud and connect your GitHub account.
3.  Select the repository and `main` branch.
4.  Set the main file path to `app.py`.
5.  Add `DATABASE_URL` in the app's **Settings → Secrets** section.
6.  Deploy the application.

Do not put database passwords or connection strings in source code,
README files, screenshots or public GitHub commits.

## 12. Database migration

During development, the application used a local SQLite database. The
user and prediction records were migrated to Supabase PostgreSQL. The
migration script verified that all source records were copied
successfully at migration time:

-   SQLite users found: 2; PostgreSQL users verified: 2.
-   SQLite predictions found: 2; PostgreSQL predictions verified: 2.

The local SQLite database was retained as a backup during migration.
These counts describe the migration run and are not live database
totals.

## 13. Security and privacy notes

-   Keep `.streamlit/secrets.toml` and all database credentials private.
-   Do not commit local database files or passwords.
-   Use strong, unique passwords for application accounts and database
    access.
-   Do not enter real patient data or personally identifiable
    information.
-   The application is an educational prototype, not a production
    healthcare system.

## 14. Limitations and responsible use

-   The dataset is entirely synthetic and fictional.
-   The model has not been clinically validated.
-   The 95% test accuracy and F1 scores apply only to the held-out
    synthetic test data used in this project.
-   The application does not provide medical diagnosis, treatment,
    triage, medicine selection or dosage recommendations.
-   It is not intended for clinical deployment or real patient-care
    decisions.

## 15. Future improvements

Potential future work includes:

-   Add automated tests for authentication, database operations and
    prediction workflows.
-   Add stronger role-based access controls and administrative audit
    logging.
-   Improve monitoring, logging and deployment observability.
-   Add database backup and recovery procedures.
-   Improve accessibility and responsive layout.
-   Add model versioning and reproducible experiment tracking.

## 16. Useful links

-   **Live application:**
    https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app
-   **GitHub repository:**
    https://github.com/noormohammad161996-cloud/healthml-studio
-   **Streamlit documentation:** https://docs.streamlit.io/
-   **Streamlit Community Cloud:** https://share.streamlit.io/
-   **Supabase documentation:** https://supabase.com/docs
-   **Python documentation:** https://docs.python.org/3/
-   **Pandas documentation:** https://pandas.pydata.org/docs/
-   **Scikit-learn documentation:** https://scikit-learn.org/stable/
-   **PostgreSQL documentation:** https://www.postgresql.org/docs/
-   **Psycopg documentation:** https://www.psycopg.org/psycopg3/docs/

------------------------------------------------------------------------

## Author

**Noor Mohammad**\
GitHub:
[@noormohammad161996-cloud](https://github.com/noormohammad161996-cloud)

------------------------------------------------------------------------

*HealthML Studio is an educational machine-learning project. All
healthcare-style records and predictions are synthetic and fictional.*
