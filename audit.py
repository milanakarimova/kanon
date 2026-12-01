"""Descriptive audit of paired empirical prediction errors."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).parent

def main():
    df=pd.read_csv(ROOT/"empirical_results/replicates.csv")
    p=df.pivot(index="seed",columns="model",values="rmse")
    assert len(p)==30 and set(p)=={"mean","linear","sparse"}
    d=p["linear"]-p["sparse"]
    rows=[]
    for margin in (0.,.05,.1,.25,.5):
        rows.append((margin,len(d),int((d>margin).sum()),
                     int((d< -margin).sum()),int((abs(d)<=margin).sum())))
    out=ROOT/"audit_results"; out.mkdir(exist_ok=True)
    summary=pd.DataFrame(rows,columns=["margin_rmse","paired_splits","sparse_better","linear_better","within_margin"])
    assert (summary[["sparse_better","linear_better","within_margin"]].sum(axis=1)==30).all()
    summary.to_csv(out/"margin_sensitivity.csv",index=False)
    pd.DataFrame([{"mean_gain":d.mean(),"median_gain":d.median(),"sd_gain":d.std(),"min_gain":d.min(),"max_gain":d.max()}]).to_csv(out/"paired_summary.csv",index=False)
    fig,ax=plt.subplots(figsize=(7,4))
    ax.scatter(d.index,d,color="#536d89"); ax.axhline(0,color="black"); ax.axhspan(-.1,.1,color="#dce7f0",alpha=.5)
    ax.set(xlabel="Repeated holdout seed",ylabel="Linear − sparse RMSE",title="Paired predictive differences")
    fig.tight_layout(); fig.savefig(out/"audit.svg"); plt.close(fig)
    print(summary.to_string(index=False)); print(d.describe())

if __name__=="__main__": main()
