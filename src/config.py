from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data'/'raw'; REF=ROOT/'data'/'reference'; MODELS=ROOT/'models'; OUTPUTS=ROOT/'outputs'
TRAIN=RAW/'healthcare_synthetic_train.csv'; TEST=RAW/'healthcare_synthetic_test.csv'
MODEL=MODELS/'healthcare_condition_model.joblib'; METRICS=OUTPUTS/'evaluation_metrics.json'; TARGET='target_condition'
