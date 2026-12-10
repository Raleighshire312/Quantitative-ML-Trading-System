"""Features use current and earlier completed bars only."""

import numpy as np
import pandas as pd

COLUMNS = ("ret_1", "vol_10", "volume_change")


def make_features(bars: pd.DataFrame) -> pd.DataFrame:
    close = bars["close"].astype(float)
    volume = bars["volume"].astype(float)
    ret = close.pct_change()
    result = pd.DataFrame(
        {
            "original_bar_index": np.arange(len(bars)),
            "ret_1": ret,
            "vol_10": ret.rolling(10).std(),
            "volume_change": volume.pct_change(),
            "time": bars["time"],
        }
    )
    result["is_learning_observation"] = np.isfinite(result[list(COLUMNS)]).all(axis=1)
    return result
