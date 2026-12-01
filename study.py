"""Repeated educational simulations: accuracy and rule-selection reproducibility."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LassoCV, LinearRegression
from sklearn.metrics import mean_squared_error

OUT = Path(__file__).parent / "study_results"

def simulate(rng, n):
    x = rng.uniform(size=(n, 3))
    y = 20 + 8*x[:,0] + 5*((x[:,0]>.5)&(x[:,1]>.6)) + rng.normal(size=n)
    return x, y

def dictionary(x):
    columns = [x[:,i] for i in range(3)]
    names = [f"x{i+1}" for i in range(3)]
    for a in (.3,.5,.7):
        for b in (.4,.6,.8):
            columns.append((x[:,0]>a)&(x[:,1]>b))
            names.append(f"x1>{a} & x2>{b}")
    return np.column_stack(columns), names

def main():
    OUT.mkdir(exist_ok=True)
    rows, selected = [], []
    for n in (100, 300, 700):
        for seed in range(30):
            rng = np.random.default_rng(seed + 1000*n)
            x,y = simulate(rng,n); xt,yt = simulate(rng,1000)
            d,names = dictionary(x); dt,_ = dictionary(xt)
            linear = LinearRegression().fit(x,y)
            sparse = LassoCV(cv=5, max_iter=20000).fit(d,y)
            a = np.sqrt(mean_squared_error(yt,linear.predict(xt)))
            b = np.sqrt(mean_squared_error(yt,sparse.predict(dt)))
            active = np.abs(sparse.coef_)>1e-8
            rows.append((n,seed,a,b,int(active.sum()),a-b))
            selected.extend((n,seed,name,int(flag)) for name,flag in zip(names,active))
    df=pd.DataFrame(rows,columns=["n","seed","linear_rmse","rule_rmse","terms","paired_gain"])
    sel=pd.DataFrame(selected,columns=["n","seed","term","selected"])
    assert len(df)==90 and np.isfinite(df.select_dtypes("number")).all().all()
    summary=df.groupby("n").agg(linear_rmse=("linear_rmse","mean"),rule_rmse=("rule_rmse","mean"),
      gain_mean=("paired_gain","mean"),gain_sd=("paired_gain","std"),mean_terms=("terms","mean"))
    freq=sel.groupby(["n","term"],as_index=False).selected.mean()
    df.to_csv(OUT/"replicates.csv",index=False); summary.to_csv(OUT/"summary.csv")
    freq.to_csv(OUT/"selection_frequency.csv",index=False)
    fig,ax=plt.subplots(1,2,figsize=(10,4))
    summary[["linear_rmse","rule_rmse"]].plot(marker="o",ax=ax[0])
    ax[0].set(ylabel="Mean held-out RMSE",xlabel="Training size")
    freq[freq.term.str.contains("&")].pivot(index="term",columns="n",values="selected").plot.barh(ax=ax[1])
    ax[1].set(xlabel="Selection frequency",xlim=(0,1))
    fig.tight_layout(); fig.savefig(OUT/"study.svg"); plt.close(fig)
    print(summary.to_string()); print(freq[freq.term=="x1>0.5 & x2>0.6"].to_string(index=False))

if __name__=="__main__": main()
