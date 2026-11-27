import pandas as pd
from src.config import REF
def verified_reference_for(label):
    path=REF/'clinician_verified_medicine_reference_template.csv'
    if not path.exists(): return pd.DataFrame()
    d=pd.read_csv(path)
    if d.empty or not {'condition_label','clinician_verified'}.issubset(d.columns): return pd.DataFrame()
    ok=d['clinician_verified'].astype(str).str.lower().isin(['true','yes','1'])
    return d[ok & (d.condition_label.astype(str)==str(label))]
