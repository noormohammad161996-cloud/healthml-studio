import json
import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from pathlib import Path
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    f1_score,
    classification_report
)

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="HealthML Studio",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

TRAIN_PATH = BASE_DIR / "data" / "raw" / "healthcare_synthetic_train.csv"
TEST_PATH = BASE_DIR / "data" / "raw" / "healthcare_synthetic_test.csv"
FULL_PATH = BASE_DIR / "data" / "raw" / "healthcare_synthetic_full.csv"

MODEL_PATH = BASE_DIR / "models" / "healthcare_condition_model.joblib"
METRICS_PATH = BASE_DIR / "outputs" / "evaluation_metrics.json"

TARGET = "target_condition"

# =========================================================
# 3. PROFESSIONAL UI CSS
# =========================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F5F7FB;
}

/* Content spacing */
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #F9FAFB;
}

/* Sidebar title */
.sidebar-title {
    font-size: 25px;
    font-weight: 800;
    color: #FFFFFF;
}

.sidebar-subtitle {
    font-size: 13px;
    color: #9CA3AF;
}

/* Dashboard title */
.dashboard-title {
    font-size: 34px;
    font-weight: 800;
    color: #111827;
}

.dashboard-subtitle {
    color: #64748B;
    font-size: 15px;
}

/* KPI card */
.metric-card {
    background: white;
    border: 1px solid #E5E7EB;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.04);
}

/* Section */
.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #1F2937;
}

/* Sidebar project status cards - improved contrast */
.status-box {
    border-radius: 12px;
    padding: 15px 16px;
    margin-bottom: 12px;
    font-weight: 700;
    line-height: 1.4;
}
.status-model {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    color: #166534 !important;
}
.status-prototype {
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    color: #1D4ED8 !important;
}
.status-box * {
    color: inherit !important;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
}

/* Tables */
[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    color: #64748B;
    text-align: center;
    font-size: 13px;
    padding-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 4. USER ACCOUNTS: SIGNUP, LOGIN AND SIGNUP TRACKING
# =========================================================

import hashlib
import hmac
import secrets
from datetime import datetime, timezone
from io import BytesIO

import psycopg
from psycopg.rows import dict_row
from psycopg import IntegrityError

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def get_db_connection():
    """Open a PostgreSQL connection using the private Streamlit secret."""
    return psycopg.connect(
        st.secrets["DATABASE_URL"],
        row_factory=dict_row
    )


def read_sql_dataframe(query, params=None):
    """Run a PostgreSQL SELECT query and return its rows as a DataFrame."""
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params or ())
            rows = cursor.fetchall()
            columns = [column.name for column in cursor.description]

    return pd.DataFrame([dict(row) for row in rows], columns=columns)


def hash_password(password, salt=None):
    """Hash passwords with PBKDF2-HMAC-SHA256."""
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 310_000)
    return salt.hex() + ":" + digest.hex()


def verify_password(password, stored_hash):
    try:
        salt_hex, expected_hex = stored_hash.split(":", 1)
        actual = hash_password(password, bytes.fromhex(salt_hex)).split(":", 1)[1]
        return hmac.compare_digest(actual, expected_hex)
    except (ValueError, TypeError):
        return False


def initialize_user_database():
    """Ensure the PostgreSQL application tables and case-insensitive indexes exist."""
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
                username TEXT NOT NULL,
                email TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'user',
                created_at TEXT NOT NULL
            )
        """)
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS users_username_lower_uq
            ON users (LOWER(username))
        """)
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS users_email_lower_uq
            ON users (LOWER(email))
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS prediction_history (
                id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
                username TEXT NOT NULL,
                created_at TEXT NOT NULL,
                input_json TEXT NOT NULL,
                predicted_class TEXT NOT NULL,
                model_name TEXT NOT NULL,
                top_scores_json TEXT NOT NULL DEFAULT '[]'
            )
        """)


def find_user(username):
    with get_db_connection() as connection:
        return connection.execute(
            "SELECT * FROM users WHERE LOWER(username) = LOWER(%s)",
            (username.strip(),)
        ).fetchone()


def register_user(username, email, password):
    username = username.strip()
    email = email.strip().lower()

    if len(username) < 3:
        return False, "Username must contain at least 3 characters."
    if not all(ch.isalnum() or ch in "._-" for ch in username):
        return False, "Username can contain letters, numbers, dot, underscore and hyphen only."
    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    try:
        with get_db_connection() as connection:
            connection.execute(
                """
                INSERT INTO users (username, email, password_hash, role, created_at)
                VALUES (%s, %s, %s, 'user', %s)
                """,
                (
                    username,
                    email,
                    hash_password(password),
                    datetime.now(timezone.utc).isoformat(timespec="seconds")
                )
            )
        return True, "Account created successfully. You can now sign in."
    except IntegrityError:
        return False, "That username or email is already registered. Please sign in or use different details."


# The existing migrated admin account is preserved. Do not create a new default admin here.
initialize_user_database()


def save_prediction(username, input_data, predicted_class, model_name, top_scores):
    """Save one educational prediction under the currently signed-in account."""
    with get_db_connection() as connection:
        row = connection.execute(
            """
            INSERT INTO prediction_history
            (username, created_at, input_json, predicted_class, model_name, top_scores_json)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id
            """,
            (
                username,
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                json.dumps(input_data, sort_keys=True),
                str(predicted_class),
                str(model_name),
                json.dumps(top_scores)
            )
        ).fetchone()
        return row["id"]

def build_prediction_pdf(record):
    """Create a downloadable PDF report for a saved synthetic prediction."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
        topMargin=18*mm, bottomMargin=18*mm
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="SmallNote", parent=styles["BodyText"], fontSize=8,
        leading=11, textColor=colors.HexColor("#8A4B08")
    ))
    story = [
        Paragraph("HealthML Studio", styles["Title"]),
        Paragraph("Educational Prediction Report", styles["Heading2"]),
        Spacer(1, 8),
        Paragraph("IMPORTANT: This report is generated from fictional synthetic data. It is not a medical diagnosis and must not be used for treatment, triage, medicine selection, or real patient-care decisions.", styles["SmallNote"]),
        Spacer(1, 14),
    ]
    created = str(record["created_at"])
    try:
        created = datetime.fromisoformat(created.replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M:%S UTC")
    except Exception:
        pass
    details = [
        ["Report ID", str(record["id"])],
        ["Username", str(record["username"])],
        ["Generated", created],
        ["Model", str(record["model_name"])],
        ["Predicted synthetic class", format_condition(record["predicted_class"])],
    ]
    table = Table(details, colWidths=[48*mm, 115*mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#EFF6FF")),
        ("TEXTCOLOR", (0,0), (-1,-1), colors.HexColor("#172554")),
        ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D1D5DB")),
        ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
        ("PADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.extend([Paragraph("Prediction Summary", styles["Heading3"]), table, Spacer(1, 14)])
    inputs = json.loads(record["input_json"])
    rows = [["Input feature", "Synthetic value"]]
    for key, value in inputs.items():
        rows.append([str(key).replace("_", " ").title(), str(value)])
    input_table = Table(rows, colWidths=[75*mm, 88*mm], repeatRows=1)
    input_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1D4ED8")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#D1D5DB")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("PADDING", (0,0), (-1,-1), 6),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.extend([Paragraph("Synthetic Input Profile", styles["Heading3"]), input_table])
    scores = json.loads(record["top_scores_json"] or "[]")
    if scores:
        story.extend([Spacer(1, 14), Paragraph("Top Model Scores (not clinical probabilities)", styles["Heading3"])])
        score_rows = [["Synthetic class", "Model score (%)"]]
        score_rows.extend([[str(x.get("class", "")), f"{float(x.get('score', 0)):.2f}%"] for x in scores])
        score_table = Table(score_rows, colWidths=[100*mm, 63*mm], repeatRows=1)
        score_table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1D4ED8")),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("GRID", (0,0), (-1,-1), 0.35, colors.HexColor("#D1D5DB")),
            ("PADDING", (0,0), (-1,-1), 6),
        ]))
        story.append(score_table)
    story.extend([Spacer(1, 18), Paragraph("Educational demonstration only. The dataset and model are artificial and are not clinically validated.", styles["SmallNote"])])
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


def get_prediction_record(record_id, username=None):
    with get_db_connection() as connection:
        if username is None:
            row = connection.execute(
                "SELECT * FROM prediction_history WHERE id = %s",
                (record_id,)
            ).fetchone()
        else:
            row = connection.execute(
                """
                SELECT * FROM prediction_history
                WHERE id = %s AND LOWER(username) = LOWER(%s)
                """,
                (record_id, username)
            ).fetchone()
    return dict(row) if row else None

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("""
    <style>
    .login-panel {max-width:520px;margin:2.8rem auto 1rem auto;padding:2rem 2.2rem;
      background:#fff;border:1px solid #e5e7eb;border-radius:20px;
      box-shadow:0 12px 35px rgba(15,23,42,.08);}
    .login-heading {font-size:29px;font-weight:800;color:#111827;}
    .login-sub {color:#64748b;font-size:14px;}
    </style>
    <div class="login-panel">
      <div style="font-size:42px">🩺</div>
      <div class="login-heading">Welcome to HealthML Studio</div>
      <p class="login-sub">Sign in or create an account to access the educational dashboard.</p>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.5, 1])
    with center:
        auth_mode = st.radio("Account", ["Sign in", "Create account"], horizontal=True, label_visibility="collapsed")

        if auth_mode == "Sign in":
            with st.form("login_form", clear_on_submit=False):
                username_input = st.text_input("Username", placeholder="Enter your username")
                password_input = st.text_input("Password", type="password", placeholder="Enter your password")
                login_submitted = st.form_submit_button("Sign in", use_container_width=True)
            if login_submitted:
                user = find_user(username_input)
                if user and verify_password(password_input, user["password_hash"]):
                    st.session_state.authenticated = True
                    st.session_state.logged_in_user = user["username"]
                    st.session_state.user_role = user["role"]
                    st.success("Login successful.")
                    st.rerun()
                else:
                    st.error("Incorrect username or password.")
            st.info("Demo administrator: username `admin` | password `HealthML@2026`", icon="🔐")
        else:
            with st.form("signup_form", clear_on_submit=True):
                new_username = st.text_input("Choose a username", placeholder="e.g. noor123")
                new_email = st.text_input("Email address", placeholder="name@example.com")
                new_password = st.text_input("Create password", type="password", help="Use at least 8 characters.")
                confirm_password = st.text_input("Confirm password", type="password")
                signup_submitted = st.form_submit_button("Create account", use_container_width=True)
            if signup_submitted:
                if new_password != confirm_password:
                    st.error("The passwords do not match.")
                else:
                    success, message = register_user(new_username, new_email, new_password)
                    if success:
                        st.success(message)
                        st.info("Select **Sign in** above and log in with your new account.")
                    else:
                        st.error(message)

        st.caption("Use fictional/demo information only. Do not enter patient data.")
    st.stop()

# =========================================================
# 5. LOAD DATA
# =========================================================

@st.cache_data
def load_datasets():

    train_df = pd.read_csv(TRAIN_PATH)
    test_df = pd.read_csv(TEST_PATH)

    if FULL_PATH.exists():
        full_df = pd.read_csv(FULL_PATH)
    else:
        full_df = pd.concat(
            [train_df, test_df],
            ignore_index=True
        )

    return train_df, test_df, full_df


@st.cache_data
def load_metrics():

    if METRICS_PATH.exists():

        with open(METRICS_PATH, "r") as file:
            return json.load(file)

    return None


@st.cache_resource

def load_model():

    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)

    return None


# =========================================================
# 6. LOAD APPLICATION DATA
# =========================================================

try:

    train_df, test_df, full_df = load_datasets()
    metrics = load_metrics()
    model_bundle = load_model()

except Exception as error:

    st.error(f"Unable to load project data: {error}")
    st.stop()


if model_bundle is None:

    st.error("Trained model not found.")
    st.warning("Please train the model first using: python -m src.train")
    st.stop()


# =========================================================
# 7. HELPER FUNCTIONS
# =========================================================

def format_condition(condition):

    return str(condition).replace("_", " ").title()


def get_test_predictions():

    pipeline = model_bundle["pipeline"]
    feature_columns = model_bundle["feature_columns"]

    X_test = test_df[feature_columns]
    y_test = test_df[TARGET]

    predictions = pipeline.predict(X_test)

    return y_test, predictions


@st.cache_data

def get_test_results():

    y_true, y_pred = get_test_predictions()

    accuracy = accuracy_score(y_true, y_pred)

    macro_f1 = f1_score(
        y_true,
        y_pred,
        average="macro"
    )

    weighted_f1 = f1_score(
        y_true,
        y_pred,
        average="weighted"
    )

    return y_true, y_pred, accuracy, macro_f1, weighted_f1


def create_metric_card(title, value, description=""):

    st.markdown(
        f"""
        <div class="metric-card">
            <p style="color:#64748B;font-size:14px;margin-bottom:8px">
                {title}
            </p>
            <h2 style="color:#111827;margin:0">
                {value}
            </h2>
            <p style="color:#94A3B8;font-size:12px;margin-top:8px">
                {description}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_chart(fig):

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# =========================================================
# 8. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🩺 HealthML Studio</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Machine Learning Healthcare Project</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    navigation_pages = [
        "Overview", "Analytics", "Prediction Lab", "My Prediction History",
        "Dataset Explorer", "About Project"
    ]
    if st.session_state.get("user_role") == "admin":
        navigation_pages.append("User Management")

    page = st.radio(
        "Select Page",
        navigation_pages,
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Project Status")

    st.markdown(
        '<div class="status-box status-model">✓ Model Trained</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="status-box status-prototype">ℹ Educational Prototype</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Synthetic data environment"
    )

    st.divider()

    st.markdown("### Technology Stack")

    st.caption(
        "Python • Pandas • NumPy • Scikit-learn • Streamlit"
    )

    st.divider()
    st.caption(f"Signed in as: {st.session_state.get('logged_in_user', 'User')} ({st.session_state.get('user_role', 'user')})")
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.pop("logged_in_user", None)
        st.session_state.pop("user_role", None)
        st.rerun()


# =========================================================
# 9. GLOBAL DISCLAIMER
# =========================================================

st.warning(
    "⚠️ Synthetic fictional data only. This application is not "
    "clinically validated and must not be used for diagnosis, "
    "treatment, triage, medicine selection or real patient-care decisions."
)


# =========================================================
# 10. OVERVIEW DASHBOARD
# =========================================================

if page == "Overview":

    st.markdown(
        '<div class="dashboard-title">Healthcare ML Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Machine learning analysis using synthetic healthcare data'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Test performance
    _, _, accuracy, macro_f1, weighted_f1 = get_test_results()

    # Dataset information
    total_records = len(full_df)

    total_features = len(
        model_bundle["feature_columns"]
    )

    total_classes = full_df[TARGET].nunique()

    selected_model = model_bundle.get(
        "selected_model",
        "Unknown"
    )

    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------

    st.markdown("### 📊 Key Performance Indicators")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        create_metric_card(
            "Total Records",
            f"{total_records:,}",
            "Synthetic dataset"
        )

    with c2:
        create_metric_card(
            "Features",
            total_features,
            "Model input features"
        )

    with c3:
        create_metric_card(
            "Target Classes",
            total_classes,
            "Classification categories"
        )

    with c4:
        create_metric_card(
            "Test Accuracy",
            f"{accuracy:.2%}",
            "Held-out synthetic test data"
        )

    st.divider()

    # -----------------------------------------------------
    # MODEL INFORMATION
    # -----------------------------------------------------

    st.markdown("### 🧠 Model Information")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("#### Selected Algorithm")

        st.success(selected_model)

        st.write(
            "The selected model was chosen using validation "
            "performance during model training."
        )

    with c2:

        st.markdown("#### Test Performance")

        st.metric(
            "Macro F1 Score",
            f"{macro_f1:.2%}"
        )

        st.metric(
            "Weighted F1 Score",
            f"{weighted_f1:.2%}"
        )

    st.divider()

    # -----------------------------------------------------
    # DATASET CLASS DISTRIBUTION
    # -----------------------------------------------------

    st.markdown("### 📈 Dataset Class Distribution")

    class_counts = (
        full_df[TARGET]
        .value_counts()
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    class_counts.plot(
        kind="barh",
        ax=ax
    )

    ax.set_xlabel("Number of Records")
    ax.set_ylabel("Synthetic Class")
    ax.set_title("Distribution of Target Classes")

    plt.tight_layout()

    show_chart(fig)

    # -----------------------------------------------------
    # DATASET SPLIT
    # -----------------------------------------------------

    st.markdown("### 📂 Dataset Split")

    split_df = pd.DataFrame({
        "Dataset": ["Training Dataset", "Testing Dataset"],
        "Records": [len(train_df), len(test_df)]
    })

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        split_df["Dataset"],
        split_df["Records"]
    )

    ax.set_ylabel("Number of Records")
    ax.set_title("Train vs Test Dataset")

    plt.tight_layout()

    show_chart(fig)


# =========================================================
# 11. ANALYTICS PAGE
# =========================================================

elif page == "Analytics":

    st.title("📊 Model Analytics")

    st.caption(
        "Detailed comparison and evaluation of machine-learning models."
    )

    if metrics is None:

        st.error("Evaluation metrics file not found.")

    else:

        _, _, accuracy, macro_f1, weighted_f1 = get_test_results()

        # -------------------------------------------------
        # TEST KPI
        # -------------------------------------------------

        st.markdown("### Model Performance")

        c1, c2, c3 = st.columns(3)

        with c1:
            create_metric_card(
                "Test Accuracy",
                f"{accuracy:.2%}",
                "Overall correct predictions"
            )

        with c2:
            create_metric_card(
                "Test Macro F1",
                f"{macro_f1:.2%}",
                "Average across all classes"
            )

        with c3:
            create_metric_card(
                "Test Weighted F1",
                f"{weighted_f1:.2%}",
                "Weighted by class frequency"
            )

        st.divider()

        # -------------------------------------------------
        # MODEL COMPARISON
        # -------------------------------------------------

        st.markdown("### 🏆 Model Comparison")

        comparison = pd.DataFrame(
            metrics["validation_comparison"]
        )

        comparison = comparison.sort_values(
            "validation_macro_f1",
            ascending=False
        )

        display_comparison = comparison.copy()

        display_comparison["validation_accuracy"] = (
            display_comparison["validation_accuracy"] * 100
        )

        display_comparison["validation_macro_f1"] = (
            display_comparison["validation_macro_f1"] * 100
        )

        display_comparison = display_comparison.rename(
            columns={
                "model": "Model",
                "validation_accuracy": "Validation Accuracy (%)",
                "validation_macro_f1": "Validation Macro F1 (%)"
            }
        )

        st.dataframe(
            display_comparison,
            use_container_width=True,
            hide_index=True
        )

        # -------------------------------------------------
        # ACCURACY COMPARISON CHART
        # -------------------------------------------------

        st.markdown("### 📈 Validation Accuracy")

        accuracy_chart = comparison.sort_values(
            "validation_accuracy"
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.barh(
            accuracy_chart["model"],
            accuracy_chart["validation_accuracy"]
        )

        ax.set_xlabel("Validation Accuracy")
        ax.set_xlim(0, 1)
        ax.set_title("Model Accuracy Comparison")

        plt.tight_layout()

        show_chart(fig)

        # -------------------------------------------------
        # MACRO F1 CHART
        # -------------------------------------------------

        st.markdown("### 🎯 Macro F1 Comparison")

        f1_chart = comparison.sort_values(
            "validation_macro_f1"
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.barh(
            f1_chart["model"],
            f1_chart["validation_macro_f1"]
        )

        ax.set_xlabel("Validation Macro F1")
        ax.set_xlim(0, 1)
        ax.set_title("Model Macro F1 Comparison")

        plt.tight_layout()

        show_chart(fig)

        # -------------------------------------------------
        # CONFUSION MATRIX
        # -------------------------------------------------

        st.markdown("### 🔥 Confusion Matrix")

        y_true, y_pred, _, _, _ = get_test_results()

        labels = sorted(
            list(set(y_true) | set(y_pred))
        )

        cm = confusion_matrix(
            y_true,
            y_pred,
            labels=labels
        )

        fig, ax = plt.subplots(figsize=(12, 9))

        image = ax.imshow(cm)

        ax.set_xticks(range(len(labels)))
        ax.set_yticks(range(len(labels)))

        ax.set_xticklabels(
            [format_condition(x) for x in labels],
            rotation=90
        )

        ax.set_yticklabels(
            [format_condition(x) for x in labels]
        )

        ax.set_xlabel("Predicted Class")
        ax.set_ylabel("Actual Class")
        ax.set_title("Test Dataset Confusion Matrix")

        fig.colorbar(image, ax=ax)

        plt.tight_layout()

        show_chart(fig)

        st.caption(
            "The confusion matrix uses the held-out synthetic test dataset."
        )


# =========================================================
# 12. PREDICTION LAB
# =========================================================

elif page == "Prediction Lab":

    st.title("🧪 Prediction Lab")

    st.caption(
        "Experiment with synthetic input features and observe the trained model."
    )

    feature_columns = model_bundle["feature_columns"]

    symptom_columns = [
        column
        for column in feature_columns
        if column in full_df.columns
        and full_df[column].dropna().isin([0, 1]).all()
        and column not in [
            "age",
            "symptom_duration_days"
        ]
    ]

    # -----------------------------------------------------
    # INPUT FORM
    # -----------------------------------------------------

    with st.form("prediction_form"):

        st.markdown("### Synthetic Profile")

        c1, c2, c3 = st.columns(3)

        with c1:

            age = st.slider(
                "Age",
                18,
                90,
                35
            )

            gender = st.selectbox(
                "Gender",
                [
                    "female",
                    "male",
                    "other_or_not_reported"
                ]
            )

        with c2:

            blood_pressure = st.selectbox(
                "Blood Pressure",
                [
                    "normal",
                    "elevated",
                    "high",
                    "not_recorded"
                ]
            )

            cholesterol = st.selectbox(
                "Cholesterol",
                [
                    "normal",
                    "borderline_high",
                    "high",
                    "not_recorded"
                ]
            )

        with c3:

            medical_history = st.selectbox(
                "Medical History",
                [
                    "none_reported",
                    "diabetes_history",
                    "hypertension_history",
                    "asthma_history",
                    "other_history"
                ]
            )

            symptom_duration = st.slider(
                "Symptom Duration (Days)",
                1,
                21,
                3
            )

        selected_symptoms = st.multiselect(
            "Select Illustrative Symptoms",
            options=symptom_columns
        )

        submitted = st.form_submit_button(
            "🔍 Generate Educational Prediction",
            use_container_width=True
        )

    # -----------------------------------------------------
    # PREDICTION
    # -----------------------------------------------------

    if submitted:

        input_data = {
            symptom: int(symptom in selected_symptoms)
            for symptom in symptom_columns
        }

        input_data.update({
            "age": age,
            "gender": gender,
            "blood_pressure_category": blood_pressure,
            "cholesterol_category": cholesterol,
            "medical_history_category": medical_history,
            "symptom_duration_days": symptom_duration
        })

        input_df = pd.DataFrame([input_data])

        input_df = input_df.reindex(
            columns=feature_columns
        )

        pipeline = model_bundle["pipeline"]

        prediction = pipeline.predict(input_df)[0]

        top_scores_for_report = []
        if hasattr(pipeline, "predict_proba"):
            probabilities_for_report = pipeline.predict_proba(input_df)[0]
            classes_for_report = pipeline.named_steps["model"].classes_
            ranked = sorted(zip(classes_for_report, probabilities_for_report), key=lambda item: item[1], reverse=True)[:5]
            top_scores_for_report = [
                {"class": str(label), "score": round(float(score) * 100, 4)}
                for label, score in ranked
            ]

        saved_prediction_id = save_prediction(
            st.session_state.get("logged_in_user", "unknown"),
            input_data, prediction, model_bundle.get("selected_model", "Unknown"),
            top_scores_for_report
        )
        st.session_state["last_prediction_id"] = saved_prediction_id

        st.divider()

        st.markdown("### Prediction Output")

        st.info(
            "This is a synthetic model classification, not a medical diagnosis."
        )

        st.markdown(
            f"""
            <div class="metric-card">
                <h4>Predicted Synthetic Class</h4>
                <h2>{format_condition(prediction)}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

        # -------------------------------------------------
        # MODEL SCORES
        # -------------------------------------------------

        if hasattr(pipeline, "predict_proba"):

            probabilities = pipeline.predict_proba(input_df)[0]

            classes = pipeline.named_steps["model"].classes_

            probability_df = pd.DataFrame({
                "Synthetic Class": classes,
                "Model Score": probabilities
            })

            probability_df = probability_df.sort_values(
                "Model Score",
                ascending=False
            ).head(5)

            probability_df["Model Score (%)"] = (
                probability_df["Model Score"] * 100
            )

            st.markdown("### 🎯 Top Model Scores")

            st.dataframe(
                probability_df[
                    ["Synthetic Class", "Model Score (%)"]
                ],
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            ax.barh(
                probability_df["Synthetic Class"],
                probability_df["Model Score (%)"]
            )

            ax.set_xlabel("Model Score (%)")
            ax.set_title("Top Synthetic Class Scores")

            plt.tight_layout()

            show_chart(fig)

        st.warning(
            "This model was trained using artificial data. "
            "Do not use its output for medical decisions."
        )

        saved_record = get_prediction_record(saved_prediction_id, st.session_state.get("logged_in_user"))
        if saved_record:
            st.download_button(
                "📄 Download this prediction report (PDF)",
                data=build_prediction_pdf(saved_record),
                file_name=f"healthml_prediction_report_{saved_prediction_id}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            st.caption(f"Saved to your prediction history. Report ID: {saved_prediction_id}")


# =========================================================
# 13. MY PREDICTION HISTORY
# =========================================================
elif page == "My Prediction History":
    st.title("🗂️ My Prediction History")
    st.caption("Review and download reports from your previous educational predictions.")
    current_username = st.session_state.get("logged_in_user", "")
    history_df = read_sql_dataframe(
        """
        SELECT id, created_at, predicted_class, model_name
        FROM prediction_history
        WHERE LOWER(username) = LOWER(%s)
        ORDER BY id DESC
        """,
        (current_username,)
    )
    st.metric("Your saved predictions", len(history_df))
    if history_df.empty:
        st.info("You have not generated any predictions yet. Open Prediction Lab to try the educational demo.")
    else:
        history_df["predicted_class"] = history_df["predicted_class"].map(format_condition)
        st.dataframe(history_df, use_container_width=True, hide_index=True)
        selected_id = st.selectbox("Choose a report to download", history_df["id"].tolist(), format_func=lambda x: f"Report #{x}")
        selected_record = get_prediction_record(int(selected_id), current_username)
        if selected_record:
            st.download_button(
                "📄 Download selected report (PDF)",
                data=build_prediction_pdf(selected_record),
                file_name=f"healthml_prediction_report_{selected_id}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
        export_df = history_df.copy()
        st.download_button(
            "📥 Download my history (CSV)",
            data=export_df.to_csv(index=False).encode("utf-8"),
            file_name="my_healthml_prediction_history.csv",
            mime="text/csv"
        )
    st.info("All records are associated with your signed-in username. These are synthetic educational outputs, not medical diagnoses.")


# =========================================================
# 14. DATASET EXPLORER
# =========================================================

elif page == "Dataset Explorer":

    st.title("📁 Dataset Explorer")

    st.caption(
        "Explore the synthetic healthcare dataset."
    )

    # -----------------------------------------------------
    # DATASET KPIs
    # -----------------------------------------------------

    c1, c2, c3 = st.columns(3)

    with c1:
        create_metric_card(
            "Dataset Records",
            f"{len(full_df):,}"
        )

    with c2:
        create_metric_card(
            "Total Columns",
            len(full_df.columns)
        )

    with c3:
        create_metric_card(
            "Missing Values",
            int(full_df.isna().sum().sum())
        )

    st.divider()

    # -----------------------------------------------------
    # FILTERS
    # -----------------------------------------------------

    st.markdown("### 🔎 Dataset Filters")

    filtered_df = full_df.copy()

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:

        selected_class = st.selectbox(
            "Filter by target class",
            ["All Classes"] + sorted(full_df[TARGET].unique().tolist())
        )

    with filter_col2:

        record_limit = st.selectbox(
            "Records to display",
            [25, 50, 100, 250, 500]
        )

    if selected_class != "All Classes":

        filtered_df = filtered_df[
            filtered_df[TARGET] == selected_class
        ]

    # -----------------------------------------------------
    # DATA PREVIEW
    # -----------------------------------------------------

    st.markdown("### Dataset Preview")

    st.dataframe(
        filtered_df.head(record_limit),
        use_container_width=True
    )

    # -----------------------------------------------------
    # SUMMARY
    # -----------------------------------------------------

    st.markdown("### Dataset Summary")

    st.dataframe(
        full_df.describe(include="all").transpose(),
        use_container_width=True
    )

    # -----------------------------------------------------
    # MISSING VALUES
    # -----------------------------------------------------

    st.markdown("### Missing Value Analysis")

    missing = full_df.isna().sum()

    missing_df = pd.DataFrame({
        "Column": missing.index,
        "Missing Values": missing.values
    })

    missing_df = missing_df.sort_values(
        "Missing Values",
        ascending=False
    )

    st.dataframe(
        missing_df,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # CLASS DISTRIBUTION
    # -----------------------------------------------------

    st.markdown("### Target Class Distribution")

    distribution = full_df[TARGET].value_counts()

    fig, ax = plt.subplots(figsize=(10, 6))

    distribution.sort_values().plot(
        kind="barh",
        ax=ax
    )

    ax.set_xlabel("Number of Records")
    ax.set_title("Synthetic Target Distribution")

    plt.tight_layout()

    show_chart(fig)

    # -----------------------------------------------------
    # FEATURE EXPLORATION
    # -----------------------------------------------------

    st.markdown("### Feature Exploration")

    available_features = [
        column
        for column in full_df.columns
        if column != "synthetic_record_id"
    ]

    selected_feature = st.selectbox(
        "Select a feature",
        available_features
    )

    feature_values = full_df[selected_feature].value_counts()

    st.dataframe(
        feature_values.head(20),
        use_container_width=True
    )

    if full_df[selected_feature].nunique() < 30:

        fig, ax = plt.subplots(figsize=(8, 4))

        full_df[selected_feature].value_counts().plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(f"Distribution: {selected_feature}")
        ax.set_ylabel("Count")

        plt.tight_layout()

        show_chart(fig)

    # -----------------------------------------------------
    # DOWNLOAD DATA
    # -----------------------------------------------------

    st.markdown("### 📥 Download Dataset")

    csv_data = full_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Synthetic Dataset CSV",
        data=csv_data,
        file_name="healthcare_synthetic_dataset.csv",
        mime="text/csv"
    )


# =========================================================
# 14. USER MANAGEMENT (ADMIN ONLY)
# =========================================================

elif page == "User Management":

    st.title("👥 User Sign-up Tracking")
    st.caption("Administrator view of accounts created in this HealthML Studio demo.")

    if st.session_state.get("user_role") != "admin":
        st.error("You do not have permission to view user accounts.")
    else:
        users_df = read_sql_dataframe(
            "SELECT id, username, email, role, created_at FROM users ORDER BY id DESC"
        )

        total_users = len(users_df)
        new_users = int((users_df["role"] == "user").sum()) if not users_df.empty else 0
        admin_users = int((users_df["role"] == "admin").sum()) if not users_df.empty else 0

        m1, m2, m3 = st.columns(3)
        with m1:
            create_metric_card("Total Accounts", total_users, "All registered accounts")
        with m2:
            create_metric_card("New User Accounts", new_users, "Non-admin signups")
        with m3:
            create_metric_card("Administrator Accounts", admin_users, "Admin access")

        prediction_activity = read_sql_dataframe(
            "SELECT id, username, created_at, predicted_class, model_name FROM prediction_history ORDER BY id DESC"
        )
        st.divider()
        st.markdown("### Prediction Activity")
        a1, a2 = st.columns(2)
        with a1:
            create_metric_card("Total Educational Predictions", len(prediction_activity), "All registered users")
        with a2:
            create_metric_card("Users Who Have Predicted", int(prediction_activity["username"].nunique()) if not prediction_activity.empty else 0, "Distinct accounts")
        if prediction_activity.empty:
            st.info("No predictions have been generated yet.")
        else:
            prediction_activity["predicted_class"] = prediction_activity["predicted_class"].map(format_condition)
            st.dataframe(prediction_activity, use_container_width=True, hide_index=True)
            st.download_button(
                "📥 Download all prediction activity (CSV)",
                data=prediction_activity.to_csv(index=False).encode("utf-8"),
                file_name="healthml_all_prediction_activity.csv",
                mime="text/csv"
            )

        st.divider()
        st.markdown("### Registered Users")
        if users_df.empty:
            st.info("No accounts have been registered yet.")
        else:
            users_df["created_at"] = pd.to_datetime(users_df["created_at"], errors="coerce", utc=True).dt.strftime("%Y-%m-%d %H:%M:%S UTC")
            st.dataframe(users_df, use_container_width=True, hide_index=True)
            st.download_button(
                "📥 Download signup report (CSV)",
                data=users_df.to_csv(index=False).encode("utf-8"),
                file_name="healthml_user_signup_report.csv",
                mime="text/csv"
            )
        st.warning("This is a local demo user registry. Keep the database private and do not store real patient information.")


# =========================================================
# 15. ABOUT PROJECT
# =========================================================

elif page == "About Project":

    st.title("ℹ️ About HealthML Studio")

    st.markdown("""
    ## Project Overview

    HealthML Studio is an educational machine-learning project
    demonstrating a complete ML workflow using synthetic,
    fictional healthcare data.

    ## Project Objectives

    - Data preparation and validation
    - Exploratory data analysis
    - Feature preprocessing
    - Machine-learning model training
    - Algorithm comparison
    - Model evaluation
    - Interactive prediction interface
    - Dashboard development

    ## Machine Learning Algorithms

    - Logistic Regression
    - Decision Tree
    - Random Forest
    - K-Nearest Neighbors
    - Support Vector Machine
    - Gradient Boosting

    ## Technology Stack

    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Streamlit
    - Matplotlib
    - Joblib

    ## Project Workflow

    1. Dataset collection/generation
    2. Data validation
    3. Exploratory Data Analysis
    4. Data preprocessing
    5. Model training
    6. Model comparison
    7. Model evaluation
    8. Interactive dashboard
    9. Educational prediction

    ## Important Limitation

    This project uses synthetic fictional data.

    The model is not medically validated and must not be used for
    real-world diagnosis, treatment, medicine selection, triage
    or patient-care decisions.
    """)

    st.divider()

    st.success(
        "Educational ML Prototype — Synthetic Data Only"
    )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        HealthML Studio | Educational Machine Learning Prototype |
        Synthetic Data Only
    </div>
    """,
    unsafe_allow_html=True
)
