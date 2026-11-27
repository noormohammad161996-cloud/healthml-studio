import json,joblib,pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score,f1_score,classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier,GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from src.config import MODELS,OUTPUTS,MODEL,METRICS,TARGET
from src.data_validation import load_data,feature_columns
from src.preprocessing import make_preprocessor
def main():
    MODELS.mkdir(exist_ok=True,parents=True); OUTPUTS.mkdir(exist_ok=True,parents=True)
    tr,te=load_data(); cols=feature_columns(tr); X,y=tr[cols],tr[TARGET]; Xt,yt=te[cols],te[TARGET]
    Xa,Xv,ya,yv=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    candidates={'Logistic Regression':LogisticRegression(max_iter=2000,class_weight='balanced'),'Decision Tree':DecisionTreeClassifier(class_weight='balanced',random_state=42),'Random Forest':RandomForestClassifier(n_estimators=200,min_samples_leaf=2,class_weight='balanced',random_state=42,n_jobs=-1),'KNN':KNeighborsClassifier(n_neighbors=5),'SVM':SVC(class_weight='balanced'),'Gradient Boosting':GradientBoostingClassifier(random_state=42)}
    rows=[]; fitted={}
    for name,est in candidates.items():
        p=Pipeline([('prep',make_preprocessor(Xa)),('model',est)]); p.fit(Xa,ya); pred=p.predict(Xv)
        r={'model':name,'validation_accuracy':float(accuracy_score(yv,pred)),'validation_macro_f1':float(f1_score(yv,pred,average='macro'))}; rows.append(r); fitted[name]=p
        print(f"{name}: accuracy={r['validation_accuracy']:.4f}, macro-F1={r['validation_macro_f1']:.4f}")
    rows.sort(key=lambda r:r['validation_macro_f1'],reverse=True); best=rows[0]['model']; p=fitted[best]; pred=p.predict(Xt)
    m={'notice':'Synthetic educational data only; not clinical evidence.','selected_model':best,'validation_comparison':rows,'test_accuracy':float(accuracy_score(yt,pred)),'test_macro_f1':float(f1_score(yt,pred,average='macro')),'test_weighted_f1':float(f1_score(yt,pred,average='weighted')),'classification_report':classification_report(yt,pred,output_dict=True,zero_division=0),'feature_columns':cols,'train_rows':len(tr),'test_rows':len(te)}
    joblib.dump({'pipeline':p,'feature_columns':cols,'selected_model':best,'synthetic_data':True},MODEL); METRICS.write_text(json.dumps(m,indent=2))
    print('\nTraining complete. Selected:',best); print('Test accuracy:',round(m['test_accuracy'],4)); print('Test macro-F1:',round(m['test_macro_f1'],4)); print('Saved model:',MODEL); print('Saved metrics:',METRICS); print('Scores reflect simulated patterns only, not medical performance.')
if __name__=='__main__': main()
