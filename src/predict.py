import joblib,pandas as pd
from src.config import MODEL
def predict_one(values):
    if not MODEL.exists(): raise FileNotFoundError('Run python -m src.train first.')
    b=joblib.load(MODEL); row=pd.DataFrame([values]).reindex(columns=b['feature_columns']); p=b['pipeline']; label=p.predict(row)[0]; scores=[]
    if hasattr(p,'predict_proba'):
        probs=p.predict_proba(row)[0]; classes=p.named_steps['model'].classes_; scores=sorted(zip(classes,probs),key=lambda x:x[1],reverse=True)[:3]
    return str(label),[(str(k),float(v)) for k,v in scores]
