"""A real-data complement to the synthetic sparse-rule study."""
from pathlib import Path
import hashlib, io, sys
from urllib.request import urlopen
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression, LassoCV
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

URL = "https://raw.githubusercontent.com/Hamzoozz/student-performance-prediction/main/data/student-mat.csv"
SHA = "e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80"

def main():
    raw = Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(URL, timeout=30).read()
    raw = raw.replace(b"\r\n", b"\n").rstrip()+b"\n"
    assert hashlib.sha256(raw).hexdigest()==SHA, "Dataset checksum mismatch"
    d=pd.read_csv(io.BytesIO(raw),sep=";")
    cols=["studytime","traveltime","failures"]
    x=d[cols].to_numpy(float); y=d.G3.to_numpy(float)
    assert len(d)==395 and np.isfinite(x).all() and np.isfinite(y).all()
    def rules(a):
        return np.column_stack([a,a[:,0]>=2,a[:,0]>=3,a[:,1]>=2,a[:,2]>=1,
             (a[:,0]>=3)&(a[:,2]==0),(a[:,0]>=2)&(a[:,1]>=2)])
    rows=[]
    for seed in range(30):
        xt,xv,yt,yv=train_test_split(x,y,test_size=.25,random_state=seed)
        linear=LinearRegression().fit(xt,yt)
        rule=LassoCV(cv=5,max_iter=20000).fit(rules(xt),yt)
        for name,p in [("mean",np.full(len(yv),yt.mean())),("linear",linear.predict(xv)),("sparse",rule.predict(rules(xv)))]:
            rows.append((seed,name,np.sqrt(mean_squared_error(yv,p))))
    df=pd.DataFrame(rows,columns=["seed","model","rmse"])
    out=Path(__file__).parent/"empirical_results"; out.mkdir(exist_ok=True)
    df.to_csv(out/"replicates.csv",index=False)
    s=df.groupby("model").rmse.agg(["mean","std"]); s.to_csv(out/"summary.csv")
    fig,ax=plt.subplots(figsize=(7,4)); df.boxplot(column="rmse",by="model",ax=ax)
    ax.set_title("UCI student mathematics: held-out RMSE"); fig.suptitle(""); ax.set_ylabel("Grade-point RMSE")
    fig.tight_layout(); fig.savefig(out/"empirical.svg"); plt.close(fig)
    print(s)

if __name__=="__main__": main()
