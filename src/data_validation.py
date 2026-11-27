import pandas as pd
from src.config import TRAIN,TEST,TARGET
def load_data():
    if not TRAIN.exists() or not TEST.exists(): raise FileNotFoundError('Put train/test CSVs in data/raw/.')
    tr,te=pd.read_csv(TRAIN),pd.read_csv(TEST)
    for n,d in [('train',tr),('test',te)]:
        if d.empty or TARGET not in d or d[TARGET].isna().any(): raise ValueError(f'Invalid {n} dataset.')
    if set(tr.columns)!=set(te.columns): raise ValueError('Train and test columns do not match.')
    return tr,te
def feature_columns(df): return [c for c in df if c not in ['synthetic_record_id',TARGET]]
