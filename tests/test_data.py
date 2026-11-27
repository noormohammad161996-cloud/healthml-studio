from src.data_validation import load_data,feature_columns
def test_data():
 tr,te=load_data()
 assert len(tr)==4000 and len(te)==1000
 assert 'synthetic_record_id' not in feature_columns(tr)
