# HealthML Studio
### Zidio Internship · Project 2 · Educational Healthcare Machine Learning Dashboard

**HealthML Studio** is an educational machine-learning application developed with Python, Streamlit, Scikit-learn and PostgreSQL. It demonstrates a complete workflow for exploring a synthetic healthcare-style dataset, evaluating a classification model, generating illustrative predictions, and maintaining user and prediction-history records.

[**Launch the live application**](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app) · [**View source code on GitHub**](https://github.com/noormohammad161996-cloud/healthml-studio)

> **Important — educational use only:** All records and target labels in this project are fictional and synthetically generated. The model has not been clinically validated. Its results must not be used for diagnosis, treatment, triage, medicine selection, dosage advice, or any real patient-care decision. The reported metrics measure performance only on this simulated dataset. Do not enter real patient information.

---

## Project at a glance

| Project detail | Description |
|---|---|
| Project name | HealthML Studio |
| Programme | Zidio Internship |
| Project sequence | Project 2 |
| Project domain | Machine Learning / Data Science |
| Application type | Interactive web dashboard |
| Machine-learning task | Multi-class classification |
| Dataset | Fictional synthetic healthcare-style data |
| Selected model | Support Vector Machine (SVM) |
| Database | PostgreSQL (Supabase) |
| Deployment | Streamlit Community Cloud |
| Author | Noor Mohammad |

### Live resources

| Resource | Link |
|---|---|
| Live application | [HealthML Studio](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app) |
| GitHub repository | [noormohammad161996-cloud/healthml-studio](https://github.com/noormohammad161996-cloud/healthml-studio) |
| Streamlit Community Cloud | [share.streamlit.io](https://share.streamlit.io/) |
| Supabase dashboard | [supabase.com/dashboard](https://supabase.com/dashboard) |

---

## 1. Project overview

HealthML Studio is the second project completed as part of the Zidio internship. The application provides an interactive environment to demonstrate how a machine-learning classification workflow can be integrated into a web dashboard.

Users can create an account, explore dataset and model information, submit illustrative input features to a trained model, review the resulting synthetic classification, and access their saved prediction history. The application also includes downloadable PDF reports and administrator-facing views.

The project is intended to demonstrate practical skills in data preparation, model training, evaluation, application development, database integration, and cloud deployment.

## 2. Key capabilities

| Module | Functionality |
|---|---|
| Account registration | Create an account using a username, email address and password |
| Sign-in | Authenticate an existing user |
| Overview dashboard | Display dataset size, feature count, target classes and model metrics |
| Model analytics | Review evaluation metrics and visualisations |
| Prediction Lab | Enter illustrative profile attributes and select synthetic symptoms |
| Prediction output | Display the model's predicted synthetic class |
| PDF reporting | Generate a downloadable educational prediction report |
| Prediction history | Review predictions associated with the signed-in account |
| CSV export | Download prediction-history data |
| Dataset Explorer | Explore the synthetic dataset and its structure |
| Administration | View user and application activity information |
| PostgreSQL persistence | Store user accounts and prediction-history records |

---

## 3. Application walkthrough

Screenshots are maintained in [`docs/screenshots/`](docs/screenshots/). The images below use repository-relative paths so GitHub can render them directly.

### 3.1 Overview dashboard

![HealthML Studio overview dashboard](docs/screenshots/01_overview.png)

The overview presents the main dataset indicators and selected model information, including the number of records, input features, target classes, and held-out synthetic test accuracy.

### 3.2 Model performance

![Model performance](docs/screenshots/02_model_performance.png)

The dashboard reports the selected Support Vector Machine model and its evaluation metrics on the synthetic test dataset.

### 3.3 Dataset class distribution

![Synthetic target class distribution](docs/screenshots/03_dataset_class_distribution.png)

This visualisation displays the distribution of the 12 simulated target classes.

### 3.4 Training and testing split

![Training and testing dataset split](docs/screenshots/04_dataset_split.png)

The dataset is split into 4,000 training records and 1,000 testing records.

### 3.5 Prediction Lab

![Prediction Lab input form](docs/screenshots/05_prediction_lab.png)

The Prediction Lab accepts illustrative input values such as age, gender, blood-pressure category, cholesterol category, medical-history category, symptom duration and selected symptoms.

### 3.6 Prediction output

![Synthetic prediction output](docs/screenshots/06_prediction_output.png)

The application displays the predicted synthetic class and clearly identifies the result as a model classification rather than a medical diagnosis.

### 3.7 Downloadable PDF report

![Educational PDF prediction report](docs/screenshots/07_pdf_report.png)

Users can generate an educational PDF containing a summary of the prediction and the submitted synthetic input profile.

### 3.8 Prediction history

![Prediction history dashboard](docs/screenshots/08_prediction_history.png)

Signed-in users can review saved prediction records, download an individual PDF report, and export their history as CSV.

### 3.9 Streamlit deployment

![Streamlit Community Cloud applications](docs/screenshots/09_streamlit_cloud_apps.png)

The application is deployed through Streamlit Community Cloud and connected to the GitHub repository.

### 3.10 Supabase project workspace

![Supabase projects](docs/screenshots/10_supabase_projects.png)

### 3.11 Supabase project overview

![Supabase HealthML Studio project overview](docs/screenshots/11_supabase_project_overview.png)

The Supabase project is used to provide managed PostgreSQL database hosting for the application.

### 3.12 Supabase request metrics

![Supabase request metrics](docs/screenshots/12_supabase_request_metrics.png)

This screenshot records a point-in-time view of database request activity. Dashboard metrics and usage values can change over time.

---

## 4. Dataset summary

The project uses a fictional dataset created for model-development and dashboard demonstration.

| Dataset characteristic | Value |
|---|---:|
| Total records | 5,000 |
| Input features | 46 |
| Simulated target classes | 12 |
| Training records | 4,000 |
| Testing records | 1,000 |

The simulated target labels include categories such as flu-like illness, common cold, migraine-like symptoms, asthma-like symptoms, anemia-like symptoms, dermatitis-like symptoms, UTI-like symptoms, arthritis-like symptoms, hypertension-risk pattern, type-2-diabetes-risk pattern, gastroenteritis-like and allergic-rhinitis.

**Dataset limitation:** These labels are artificial examples. They are not diagnoses, and the dataset does not represent actual patients, clinical prevalence, or validated medical relationships.

---

## 5. Machine-learning approach and evaluation

The application uses a trained **Support Vector Machine (SVM)** classifier. The selected model was chosen based on validation performance during model development.

| Metric | Reported result |
|---|---:|
| Test accuracy | 95.00% |
| Macro F1 score | 94.99% |
| Weighted F1 score | 95.00% |

These figures refer only to the held-out synthetic test dataset. They should not be interpreted as clinical accuracy or evidence of real-world medical performance.

The trained model artifact is stored in `models/`, while evaluation output is stored in `outputs/`.

---

## 6. Technology stack

| Technology | Role in the project |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application and dashboard |
| Pandas | Data loading, transformation and tabular analysis |
| NumPy | Numerical computing |
| Scikit-learn | Data preprocessing, model training and evaluation |
| Support Vector Machine | Selected classification algorithm |
| Joblib | Model persistence |
| Matplotlib | Data visualisation |
| PostgreSQL | Persistent relational database |
| Supabase | Managed PostgreSQL hosting |
| Psycopg | Python PostgreSQL database driver |
| ReportLab | PDF report generation |
| Git | Version control |
| GitHub | Source-code repository and collaboration |
| Streamlit Community Cloud | Application deployment |
| Ubuntu / WSL | Local development environment |
| Visual Studio Code | Code editor and development environment |

---

## 7. High-level application architecture

```text
                         User / Administrator
                                  |
                                  v
                         Streamlit Application
                                  |
             +--------------------+--------------------+
             |                    |                    |
             v                    v                    v
       Authentication        Prediction Lab       Dashboard /
             |                    |                 Analytics
             |                    v
             |             Input preprocessing
             |                    |
             |                    v
             |             Trained SVM model
             |                    |
             |                    v
             |          Synthetic class output
             |                    |
             |             +------+------+
             |             |             |
             v             v             v
        PostgreSQL     Prediction     PDF report
        (Supabase)      history       generation
             |
             v
     User and prediction records
```

This diagram represents the application's high-level logical workflow. The Streamlit application loads the trained model for prediction, while Supabase PostgreSQL provides persistent storage for application records.

---

## 8. Repository structure

```text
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

Local development files such as `.venv/`, `.streamlit/secrets.toml`, `.env`, local database files and temporary backups should remain outside the public repository.

---

## 9. Run locally

### Prerequisites

- Python 3.12 or a compatible Python version
- Git
- PostgreSQL connection details for database-backed features

### Step 1 — Clone the repository

```bash
git clone https://github.com/noormohammad161996-cloud/healthml-studio.git
cd healthml-studio
```

### Step 2 — Create a virtual environment

**Ubuntu / WSL**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure the database secret

Create `.streamlit/secrets.toml` in the project root:

```toml
DATABASE_URL = "YOUR_POSTGRESQL_CONNECTION_STRING"
```

Replace the placeholder with your own PostgreSQL connection string. Keep this file private and do not commit it to GitHub.

### Step 5 — Start the application

```bash
streamlit run app.py
```

Open the local address shown in the terminal, normally `http://localhost:8501`.

---

## 10. Cloud deployment

The application is deployed using **Streamlit Community Cloud** and linked to the GitHub repository.

| Setting | Deployment value |
|---|---|
| Repository | `noormohammad161996-cloud/healthml-studio` |
| Branch | `main` |
| Application entry point | `app.py` |
| Hosting platform | Streamlit Community Cloud |
| Database service | Supabase PostgreSQL |
| Required secret | `DATABASE_URL` |

To deploy a copy of the project:

1. Fork the GitHub repository.
2. Connect GitHub to Streamlit Community Cloud.
3. Select the repository and `main` branch.
4. Set the main file path to `app.py`.
5. Add `DATABASE_URL` under the application's **Settings → Secrets**.
6. Deploy the application.

Never add database passwords, tokens or connection strings to the source code or public repository.

---

## 11. Database integration

The application uses **PostgreSQL hosted on Supabase** for persistent user-account and prediction-history data.

During development, a local SQLite database was used before the migration to PostgreSQL. A migration verification was performed during the development process. The local SQLite database was retained as a backup while the PostgreSQL integration was being verified.

Database credentials and connection strings are intentionally not included in this repository.

---

## 12. Security and responsible use

- Keep `.streamlit/secrets.toml` and `.env` out of version control.
- Never publish database passwords, API keys, access tokens or private connection strings.
- Use strong, unique passwords.
- Do not submit real patient records or personally identifiable information.
- Treat all dataset labels and model outputs as synthetic educational examples.
- Do not use this application to make healthcare or patient-care decisions.
- This prototype is not a clinically validated or production medical system.

---

## 13. Potential future improvements

- Expand automated tests for authentication, database operations and prediction workflows.
- Improve role-based access controls and administrative audit trails.
- Add application monitoring, structured logging and operational alerts.
- Document database backup and recovery procedures.
- Improve accessibility and responsive layouts.
- Add model versioning and experiment tracking.

---

## 14. Technical documentation

- [Python documentation](https://docs.python.org/3/)
- [Streamlit documentation](https://docs.streamlit.io/)
- [Pandas documentation](https://pandas.pydata.org/docs/)
- [NumPy documentation](https://numpy.org/doc/)
- [Scikit-learn documentation](https://scikit-learn.org/stable/)
- [Matplotlib documentation](https://matplotlib.org/stable/)
- [PostgreSQL documentation](https://www.postgresql.org/docs/)
- [Supabase documentation](https://supabase.com/docs)
- [Psycopg documentation](https://www.psycopg.org/psycopg3/docs/)
- [ReportLab documentation](https://www.reportlab.com/docs/reportlab-userguide.pdf)
- [Git documentation](https://git-scm.com/doc)
- [Streamlit Community Cloud](https://share.streamlit.io/)

---

## Author

**Noor Mohammad**  
Zidio Internship · Project 2 — HealthML Studio

- GitHub profile: [github.com/noormohammad161996-cloud](https://github.com/noormohammad161996-cloud)
- Project repository: [healthml-studio](https://github.com/noormohammad161996-cloud/healthml-studio)
- Live application: [HealthML Studio](https://healthml-studiogit-b9vfmgl4zmbuaupj4wtudc.streamlit.app)

---

*HealthML Studio is an educational machine-learning project built with fictional synthetic data. It is not intended for clinical or real-world medical use.*
