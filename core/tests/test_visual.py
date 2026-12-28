import os
import sys
import types

import matplotlib

matplotlib.use("Agg")

import pandas as pd

# Import core.visual without executing core.__init__ (which pulls heavy deps).
SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)
if "core" not in sys.modules:
    pkg = types.ModuleType("core")
    pkg.__path__ = [os.path.join(SRC, "core")]
    sys.modules["core"] = pkg

from core.visual import Visual  # noqa: E402


def _sample_df():
    return pd.DataFrame(
        {
            "age": [10, 20, 30, 40, 50, 60],
            "score": [1, 2, 3, 4, 5, 6],
            "target": [0, 0, 1, 1, 1, 2],
            "group": ["a", "a", "b", "b", "c", "c"],
        }
    )


def test_correlation_view_returns_figure_for_numerical_columns():
    vis = Visual(_sample_df())
    fig = vis.correlation_view()
    assert fig is not None
    ax = fig.axes[0]
    labels = [t.get_text() for t in ax.get_xticklabels()]
    assert "age" in labels
    assert "group" not in labels


def test_frequency_distribution_bins_numerical_columns():
    vis = Visual(_sample_df())
    fig = vis.frequency_distribution("age", bins=3)
    assert fig is not None
    ax = fig.axes[0]
    assert ax.get_title() == "Frequency graph age"
    assert len(ax.patches) == 3


def test_trend_with_target_plots_relation():
    vis = Visual(_sample_df())
    fig = vis.trend_with_target("age", "target")
    assert fig is not None
    ax = fig.axes[0]
    assert ax.get_xlabel() == "age"
    assert ax.get_ylabel() == "target"
    assert len(ax.lines) == 1


def test_relation_with_other_feature_plots_scatter():
    vis = Visual(_sample_df())
    fig = vis.relation_with_feature("age", "score")
    assert fig is not None
    ax = fig.axes[0]
    assert len(ax.collections) == 1
    assert ax.get_xlabel() == "age"
    assert ax.get_ylabel() == "score"
