# Healthcare ML project

IMPORTANT: Included 5,000-row CSVs are fully synthetic and fictional (40 illustrative binary symptom features, 12 simulated target labels). Not patient data, clinically validated or representative of disease prevalence. Metrics only measure learning of simulated patterns. Never use for diagnosis, triage, treatment or medicine/dosage recommendations.

## Ubuntu / WSL
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
If `(.venv)` already appears, just install requirements.

## Train and compare six models
```bash
python -m src.train
```
Selects using validation macro-F1 and evaluates once on the held-out test CSV. Creates `models/healthcare_condition_model.joblib` and `outputs/evaluation_metrics.json`.

## Run dashboard
```bash
streamlit run app.py
```
The medicine reference template is intentionally blank. Only trusted current content reviewed by a qualified clinician may be added; predicted labels must never trigger prescriptions.
