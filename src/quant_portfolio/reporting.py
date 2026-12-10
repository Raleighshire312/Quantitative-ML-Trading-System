import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def charts(metrics, output):
    plt.style.use("seaborn-v0_8-whitegrid")
    report=metrics["classification"]
    fig,ax=plt.subplots()
    x=[v["predicted"] for v in report["reliability"]]; y=[v["observed"] for v in report["reliability"]]
    ax.plot([0,1],[0,1],"--",color="gray",label="ideal"); ax.scatter(x,y,label="calibrated")
    ax.set(xlabel="Mean predicted probability",ylabel="Observed rate",title="Synthetic reliability")
    ax.legend(); fig.savefig(output/"reliability.png",dpi=140); plt.close(fig)
    fig,ax=plt.subplots()
    names=["Raw","Calibrated","Training baseline"]; values=[report["raw_brier"],report["calibrated_brier"],report["baseline_brier"]]
    ax.bar(names,values); ax.set(ylabel="Brier score (lower is better)",title="Synthetic model comparison")
    fig.savefig(output/"model_comparison.png",dpi=140); plt.close(fig)
    curve=np.asarray(metrics["simulation"]["strategy"]["equity"])
    fig,axes=plt.subplots(2,1,sharex=True)
    axes[0].plot(curve,label="policy"); axes[0].plot(metrics["simulation"]["buy_and_hold"]["equity"],label="buy and hold"); axes[0].legend(); axes[0].set(ylabel="Synthetic equity")
    peak=np.maximum.accumulate(np.r_[1000.,curve])[1:]
    axes[1].plot(curve/peak-1); axes[1].set(xlabel="Evaluation session",ylabel="Drawdown")
    fig.suptitle("Synthetic simulation; fees and slippage included")
    fig.savefig(output/"equity_drawdown.png",dpi=140); plt.close(fig)


