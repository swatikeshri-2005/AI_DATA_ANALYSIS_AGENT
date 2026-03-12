import matplotlib.pyplot as plt # type: ignore
import pandas as pd # type: ignore  # noqa: F401


def create_chart(df):
    """
    Create simple visualization
    """
    if df.empty:
        return None

    fig, ax = plt.subplots()

    df.plot(
        kind="bar",
        ax=ax
    )

    return fig