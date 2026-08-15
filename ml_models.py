import numpy as np
from sklearn.ensemble import RandomForestClassifier,RandomForestRegressor
def train_models():
    rng=np.random.default_rng(42); X=[];y=[]
    for _ in range(2500):
        a=rng.uniform(40,100);m=rng.uniform(30,100);s=rng.uniform(30,100);score=.45*a+.35*m+.2*s
        X.append([a,m,s]);y.append("Low" if score>=75 else ("Medium" if score>=60 else "High"))
    risk=RandomForestClassifier(n_estimators=150,random_state=42).fit(X,y)
    X=[];y=[]
    for _ in range(2500):
        cg=rng.uniform(4.5,10);a=rng.uniform(40,100);sk=rng.uniform(30,100)
        X.append([cg,a,sk]);y.append(np.clip(cg/10*45+a/100*20+sk/100*35+rng.normal(0,5),0,100))
    placement=RandomForestRegressor(n_estimators=150,random_state=42).fit(X,y)
    years=np.array([2022,2023,2024,2025,2026]).reshape(-1,1); apps=np.array([4200,4600,5100,5500,5900])
    admission=RandomForestRegressor(n_estimators=100,random_state=42).fit(years,apps)
    X=[];y=[]
    for _ in range(1000):
        u=rng.integers(50,1000);cap=rng.integers(max(100,u),1500);X.append([u,cap]);y.append(max(0,u+rng.normal(u*.08,u*.04)))
    resource=RandomForestRegressor(n_estimators=100,random_state=42).fit(X,y)
    return {"risk":risk,"placement":placement,"admission":admission,"resource":resource}
def predict_student_risk(m,a,b,c):return m.predict([[a,b,c]])[0]
def predict_placement(m,cg,a,sk):return float(np.clip(m.predict([[cg,a,sk]])[0],0,100))
def forecast_admissions(m,df):return float(max(0,m.predict([[int(df.year.max())+1]])[0]))
def predict_resource_demand(m,u,c):return float(max(0,m.predict([[u,c]])[0]))
