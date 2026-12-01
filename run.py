"""Sparse rule regression on a fictional educational dataset."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.linear_model import LassoCV, LinearRegression
from sklearn.metrics import mean_squared_error

def main():
    rng = np.random.default_rng(42)
    x = rng.uniform(0, 1, (1000, 3))
    y = 20 + 8*x[:, 0] + 5*(x[:, 0] > .5)*(x[:, 1] > .6) + rng.normal(0, 1, len(x))
    train, test = x[:700], x[700:]
    yt, yv = y[:700], y[700:]
    # Fixed, interpretable thresholds chosen before fitting.
    def design(a):
        return np.column_stack([a, a[:,0] > .5, a[:,1] > .6,
                                (a[:,0] > .5) & (a[:,1] > .6)])
    models = {"linear": LinearRegression().fit(train, yt),
              "sparse rules": LassoCV(cv=5, random_state=42).fit(design(train), yt)}
    rows = []
    for name, model in models.items():
        p = model.predict(design(test) if name == "sparse rules" else test)
        rows.append((name, np.sqrt(mean_squared_error(yv, p))))
    out = Path(__file__).parent / "results"; out.mkdir(exist_ok=True)
    df = pd.DataFrame(rows, columns=["model", "test_rmse"])
    assert np.isfinite(df.test_rmse).all()
    df.to_csv(out/"metrics.csv", index=False)
    pd.DataFrame({"term":["x1","x2","x3","x1>.5","x2>.6","interaction"],
                  "coefficient":models["sparse rules"].coef_}).to_csv(out/"rules.csv", index=False)
    fig, ax = plt.subplots(); ax.bar(df.model, df.test_rmse, color=["#a5a5a5","#536d89"])
    ax.set_ylabel("held-out RMSE"); ax.set_title("Sparse rules vs linear baseline")
    fig.tight_layout(); fig.savefig(out/"summary.svg"); plt.close(fig)
    print(df.to_string(index=False))

if __name__ == "__main__":
    main()
