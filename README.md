# HealthML Studio

### Zidio Internship --- Project 2 \| Educational Healthcare Machine-Learning Dashboard

An interactive educational machine-learning application built with
**Python, Streamlit, Scikit-learn and PostgreSQL**. HealthML Studio
demonstrates a complete workflow for exploring a synthetic
healthcare-style dataset, evaluating a classification model, generating
illustrative predictions, and storing account and prediction-history
data.

```{=html}
<p align="left">
```
`<a href="https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app">`{=html}`<img src="https://img.shields.io/badge/Live%20App-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Live app">`{=html}`</a>`{=html}
`<a href="https://github.com/noormohammad161996-cloud/healthml-studio">`{=html}`<img src="https://img.shields.io/badge/Source-GitHub-181717?logo=github&logoColor=white" alt="GitHub repository">`{=html}`</a>`{=html}
`<a href="https://www.python.org/">`{=html}`<img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python">`{=html}`</a>`{=html}
`<a href="https://streamlit.io/">`{=html}`<img src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">`{=html}`</a>`{=html}
`<a href="https://www.postgresql.org/">`{=html}`<img src="https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white" alt="PostgreSQL">`{=html}`</a>`{=html}
```{=html}
</p>
```
> \[!CAUTION\] **Synthetic data and educational prototype only.** This
> project uses fictional, artificially generated data. It is not
> clinically validated and must not be used for diagnosis, treatment,
> triage, medicine selection, dosage advice, or real patient-care
> decisions. The model metrics describe performance on a simulated
> dataset only and do not represent clinical accuracy. Do not enter real
> patient information or personal sensitive data.

------------------------------------------------------------------------

## Project information

  Item                    Details
  ----------------------- --------------------------------------------------
  Project                 HealthML Studio
  Programme               Zidio Internship
  Project sequence        Second internship project
  Project category        Healthcare-style Machine Learning / Data Science
  Application             Streamlit web dashboard
  Machine-learning task   Multi-class classification
  Dataset                 Fictional synthetic dataset
  Selected model          Support Vector Machine (SVM)
  Database                PostgreSQL hosted on Supabase
  Deployment              Streamlit Community Cloud
  Author                  Noor Mohammad

## Live links

-   **Live application:** [Launch HealthML
    Studio](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)
-   **GitHub repository:**
    [healthml-studio](https://github.com/noormohammad161996-cloud/healthml-studio)
-   **Streamlit Community Cloud:**
    [share.streamlit.io](https://share.streamlit.io/)
-   **Supabase:** [Supabase Dashboard](https://supabase.com/dashboard)

Create an account or sign in to explore the deployed dashboard. Use
fictional/demo information only.

------------------------------------------------------------------------

## 1. Project overview

HealthML Studio is an interactive machine-learning application developed
as the second project in the Zidio internship. It demonstrates an
end-to-end educational ML workflow using a fictional healthcare-style
dataset.

The application allows users to: - Create an account and sign in. - View
an overview of dataset and model performance. - Explore model analytics
and dataset distributions. - Enter an illustrative profile and select
symptoms in the Prediction Lab. - Generate a synthetic classification
result. - Download an educational PDF report. - Review saved prediction
history and export it as CSV. - Access administrator views for user and
activity management.

The deployed application uses **Supabase PostgreSQL** to persist user
accounts and prediction-history records.

## 2. Application screenshots

The screenshots below are stored in `docs/screenshots/`. Add the two new
authentication screenshots using the filenames `13_signup_page.png` and
`14_login_page.png` in that folder.

### Account creation and sign-in

![HealthML Studio account creation
page](docs/screenshots/13_signup_page.png)

*The registration page collects a username, email address, password and
password confirmation.*

![HealthML Studio sign-in page](docs/screenshots/14_login_page.png)

*The sign-in page allows a registered user to access the application.
The deployed page may display demo administrator information; do not
treat demo credentials as production credentials.*

### Overview dashboard

![HealthML Studio overview dashboard](docs/screenshots/01_overview.png)

The overview displays 5,000 synthetic records, 46 features, 12 target
classes and 95.00% held-out synthetic test accuracy. The model
information panel identifies SVM as the selected algorithm and shows a
macro F1 score of 94.99% and weighted F1 score of 95.00%.

### Model performance

![Model performance
dashboard](docs/screenshots/02_model_performance.png)

### Dataset exploration and distribution

![Synthetic target class
distribution](docs/screenshots/03_dataset_class_distribution.png)

![Training and testing dataset
split](docs/screenshots/04_dataset_split.png)

The dataset contains 4,000 training records and 1,000 testing records.

### Prediction Lab and prediction output

![Prediction Lab input form](docs/screenshots/05_prediction_lab.png)

![Synthetic prediction
output](docs/screenshots/06_prediction_output.png)

The Prediction Lab accepts illustrative inputs such as age, gender,
blood-pressure category, cholesterol category, medical-history category,
symptom duration and selected symptoms. Its output is a synthetic model
classification, not a medical diagnosis.

### PDF report and prediction history

![Educational PDF prediction report](docs/screenshots/07_pdf_report.png)

![Prediction history
dashboard](docs/screenshots/08_prediction_history.png)

Users can download an educational PDF report, review saved predictions
associated with their signed-in account, and export their history as
CSV. The number of records shown in a screenshot reflects the time it
was captured.

### Streamlit deployment

![Streamlit Community Cloud app
list](docs/screenshots/09_streamlit_cloud_apps.png)

The application is deployed through Streamlit Community Cloud from the
GitHub repository's `main` branch, using `app.py` as its entry point.

### Supabase PostgreSQL project

![Supabase organization
projects](docs/screenshots/10_supabase_projects.png)

![HealthML Studio Supabase project
overview](docs/screenshots/11_supabase_project_overview.png)

The Supabase project overview screenshot shows the project as Healthy,
with Nano compute in the Northeast Asia (Tokyo) region. Database
passwords and connection strings are intentionally excluded from this
repository.

![Supabase database request
metrics](docs/screenshots/12_supabase_request_metrics.png)

The captured request-metrics screenshot showed 66 total requests and a
100% success rate in the selected last-60-minutes view. These are
historical, time-specific dashboard readings and will change as the
project is used.

> **Screenshot note:** Cloud metrics, database activity, prediction
> history and usage figures are snapshots. They may differ from current
> values.

------------------------------------------------------------------------

## 3. Main application features

  -----------------------------------------------------------------------
  Feature                             Description
  ----------------------------------- -----------------------------------
  User registration                   Create an account with username,
                                      email and password

  User sign-in                        Authenticate an existing account

  Administrator view                  View user-management and
                                      signup/activity information

  Overview                            Display dataset size, feature
                                      count, target classes and model
                                      metrics

  Analytics                           Review model evaluation and
                                      performance visualisations

  Prediction Lab                      Enter illustrative profile and
                                      symptom features

  Prediction output                   Display the predicted synthetic
                                      class with a safety disclaimer

  Prediction history                  Store and display records for the
                                      signed-in user

  PDF report                          Generate a downloadable educational
                                      prediction report

  CSV export                          Download prediction history

  Dataset Explorer                    Explore the synthetic dataset

  PostgreSQL persistence              Store account and
                                      prediction-history records in
                                      Supabase PostgreSQL
  -----------------------------------------------------------------------

## 4. Dataset details

The project uses a fictional synthetic dataset containing:

  Dataset property             Value
  -------------------------- -------
  Total records                5,000
  Model input features            46
  Simulated target classes        12
  Training records             4,000
  Testing records              1,000

The target labels are simulated categories such as: - Flu-like illness -
Common cold - Migraine-like symptoms - Asthma-like symptoms -
Anemia-like symptoms - Dermatitis-like symptoms - UTI-like symptoms -
Arthritis-like symptoms - Hypertension-risk pattern -
Type-2-diabetes-risk pattern - Gastroenteritis-like - Allergic-rhinitis

These are synthetic labels created for an educational classification
exercise. They are not clinical labels derived from real patient
records.

## 5. Machine-learning model and evaluation

The selected algorithm shown in the deployed dashboard is **Support
Vector Machine (SVM)**. The model was selected using validation
performance during training.

  Evaluation metric     Result on synthetic test data
  ------------------- -------------------------------
  Accuracy                                     95.00%
  Macro F1 score                               94.99%
  Weighted F1 score                            95.00%

These scores describe performance on this project's held-out synthetic
test dataset only. They do not demonstrate clinical accuracy, medical
usefulness or real-world healthcare performance.

The trained model artifact and evaluation output are stored in the
`models/` and `outputs/` directories.

## 6. Technology stack and tools

  -----------------------------------------------------------------------
  Area                    Technology / Tool       Purpose
  ----------------------- ----------------------- -----------------------
  Programming language    Python                  Application and ML
                                                  development

  Web application         Streamlit               Interactive dashboard
                                                  and UI

  Data manipulation       Pandas                  Dataset handling and
                                                  tabular operations

  Numerical computing     NumPy                   Numerical operations

  Machine learning        Scikit-learn            Model training and
                                                  evaluation

  Selected algorithm      Support Vector Machine  Multi-class
                          (SVM)                   classification

  Model persistence       Joblib                  Saving and loading the
                                                  trained model

  Visualisation           Matplotlib              Charts and plots

  Database                PostgreSQL              Persistent user and
                                                  prediction data

  Database hosting        Supabase                Managed PostgreSQL
                                                  service

  Database driver         Psycopg                 Python-to-PostgreSQL
                                                  connectivity

  PDF generation          ReportLab               Downloadable prediction
                                                  reports

  Source control          Git                     Version control

  Code hosting            GitHub                  Repository and source
                                                  management

  Deployment              Streamlit Community     Hosting the Streamlit
                          Cloud                   app

  Development environment Ubuntu on WSL           Local development
                                                  environment

  IDE                     Visual Studio Code      Code editing and
                                                  project development
  -----------------------------------------------------------------------

## 7. High-level architecture

``` text
                         User / Administrator
                                  |
                                  v
                       Streamlit Web Application
                                  |
             +--------------------+--------------------+
             |                    |                    |
             v                    v                    v
       Authentication       Prediction Lab       Dashboard /
             |                    |                Analytics
             |                    v
             |             Input preprocessing
             |                    |
             |                    v
             |             Trained SVM model
             |                    |
             |                    v
             |          Synthetic class prediction
             |                    |
             |             +------+------+
             |             |             |
             v             v             v
        PostgreSQL     Prediction     PDF report
        (Supabase)      history      generation
             |
             v
     User and prediction records
```

This is a high-level logical view. The Streamlit application loads the
trained model for inference. PostgreSQL, hosted by Supabase, is used for
account and prediction-history persistence.

## 8. Repository structure

The main project structure is organised as follows. Some local
development and migration helper files may also exist in the working
copy.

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
│       ├── 01_overview.png
│       ├── 02_model_performance.png
│       ├── 03_dataset_class_distribution.png
│       ├── 04_dataset_split.png
│       ├── 05_prediction_lab.png
│       ├── 06_prediction_output.png
│       ├── 07_pdf_report.png
│       ├── 08_prediction_history.png
│       ├── 09_streamlit_cloud_apps.png
│       ├── 10_supabase_projects.png
│       ├── 11_supabase_project_overview.png
│       ├── 12_supabase_request_metrics.png
│       ├── 13_signup_page.png
│       └── 14_login_page.png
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
local database files should not be committed. Keep database credentials
outside source control.

## 9. Run the project locally

### Prerequisites

-   Python 3.12 or a compatible Python version
-   Git
-   PostgreSQL database access and a connection URL for
    PostgreSQL-backed authentication and prediction history

### Clone the repository

``` bash
git clone https://github.com/noormohammad161996-cloud/healthml-studio.git
cd healthml-studio
```

### Create and activate a virtual environment

**Ubuntu / WSL**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Install dependencies

``` bash
pip install -r requirements.txt
```

### Configure the database secret

Create the file `.streamlit/secrets.toml` in the project directory:

``` toml
DATABASE_URL = "YOUR_POSTGRESQL_CONNECTION_STRING"
```

Use your own Supabase PostgreSQL connection string. Never share the
connection string, database password or secret values publicly. Ensure
`.streamlit/secrets.toml` is excluded by `.gitignore`.

### Run Streamlit

``` bash
streamlit run app.py
```

Open the local URL printed in the terminal, normally
`http://localhost:8501`.

## 10. Deployment

The live application is hosted on **Streamlit Community Cloud** and
connected to the GitHub repository.

  Deployment setting          Value
  --------------------------- --------------------------------------------
  Repository                  `noormohammad161996-cloud/healthml-studio`
  Branch                      `main`
  Main file                   `app.py`
  Hosting                     Streamlit Community Cloud
  Database                    Supabase PostgreSQL
  Required Streamlit secret   `DATABASE_URL`

To deploy your own copy:

1.  Fork or clone the GitHub repository.
2.  Connect your GitHub account to Streamlit Community Cloud.
3.  Select the repository and `main` branch.
4.  Set the application entry point to `app.py`.
5.  Add `DATABASE_URL` in the app's **Settings → Secrets** section.
6.  Deploy the application.

Do not place database passwords or connection strings in source code,
README files, screenshots or public GitHub commits.

## 11. Database and migration

During development, the application used a local SQLite database. User
and prediction-history records were migrated to Supabase PostgreSQL. The
migration verification recorded:

  Migration check        SQLite source   PostgreSQL verified
  -------------------- --------------- ---------------------
  User records                       2                     2
  Prediction records                 2                     2

These counts describe the migration verification at that time, not the
current live database totals. The local SQLite database was retained as
a backup during migration.

## 12. Security, privacy and responsible use

-   Keep `.streamlit/secrets.toml` and database credentials private.
-   Never commit passwords, connection strings, tokens or local secret
    files.
-   Use strong, unique passwords.
-   Do not enter real patient data or personally identifiable
    information.
-   The dataset and predictions are synthetic and fictional.
-   The model has not been clinically validated.
-   The app is an educational prototype, not a production healthcare
    system.
-   Do not use the app for diagnosis, treatment, triage, medicine
    selection, dosage advice or real patient-care decisions.

## 13. Future enhancements

Possible future improvements include: - Add automated tests for
authentication, database operations and prediction workflows. - Improve
role-based access control and administrative audit logging. - Add
monitoring, logging and deployment observability. - Define database
backup and recovery procedures. - Improve accessibility and responsive
design. - Add model versioning and reproducible experiment tracking.

## 14. Useful documentation links

-   [Live HealthML Studio
    application](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)
-   [GitHub
    repository](https://github.com/noormohammad161996-cloud/healthml-studio)
-   [Python documentation](https://docs.python.org/3/)
-   [Streamlit documentation](https://docs.streamlit.io/)
-   [Streamlit Community Cloud](https://share.streamlit.io/)
-   [Pandas documentation](https://pandas.pydata.org/docs/)
-   [NumPy documentation](https://numpy.org/doc/)
-   [Scikit-learn documentation](https://scikit-learn.org/stable/)
-   [Matplotlib documentation](https://matplotlib.org/stable/)
-   [PostgreSQL documentation](https://www.postgresql.org/docs/)
-   [Supabase documentation](https://supabase.com/docs)
-   [Psycopg documentation](https://www.psycopg.org/psycopg3/docs/)
-   [ReportLab
    documentation](https://www.reportlab.com/docs/reportlab-userguide.pdf)
-   [Git documentation](https://git-scm.com/doc)

------------------------------------------------------------------------

## Author

**Noor Mohammad**\
**Zidio Internship --- Project 2: HealthML Studio**

-   GitHub:
    [@noormohammad161996-cloud](https://github.com/noormohammad161996-cloud)
-   Project repository:
    [healthml-studio](https://github.com/noormohammad161996-cloud/healthml-studio)
-   Live project: [HealthML
    Studio](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)

------------------------------------------------------------------------

*HealthML Studio is an educational machine-learning project. All
healthcare-style records and predictions are synthetic and fictional.*
