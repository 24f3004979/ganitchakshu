# VISUALS HANDLE
"""
Utility set specialised for visualization functions,
with core foundational visualisation functions.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def build_plot(x, y, title: str, kind: str = "bar", xlabel: str = "", ylabel: str = ""):
    """Build a simple plot and return the figure."""
    fig, ax = plt.subplots()
    if kind == "line":
        ax.plot(x, y)
    else:
        ax.bar(x, y)
    ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    fig.tight_layout()
    return fig


def freq_plot(
    element,
    column_name,
    pick=5,
    others=False,
    bins=10,
    plt_arguments=None,
):
    """
    Build a frequency distribution plot.

    - Categorical columns: top-N value counts (optional "others" bucket).
    - Numerical columns: binned frequency overview.
    """
    arguments = plt_arguments or {}
    title_shot = arguments.get("title", f"Frequency graph {column_name}")

    if pd.api.types.is_numeric_dtype(element):
        series = pd.to_numeric(element, errors="coerce").dropna()
        if series.empty:
            fig, ax = plt.subplots()
            ax.set_title(title_shot)
            ax.text(0.5, 0.5, "No numeric data", ha="center", va="center")
            return fig
        counts, edges = np.histogram(series, bins=bins)
        labels = [f"{edges[i]:.2g}-{edges[i + 1]:.2g}" for i in range(len(counts))]
        fig, ax = plt.subplots(figsize=(max(6, len(labels) * 0.6), 4))
        ax.bar(labels, counts)
        ax.set_title(title_shot)
        ax.set_xlabel(column_name)
        ax.set_ylabel("Frequency")
        ax.tick_params(axis="x", rotation=45)
        fig.tight_layout()
        return fig

    frequency_index = element.value_counts(dropna=False)
    all_elements = list(frequency_index.index)
    targets = list(all_elements[:pick])
    values = list(frequency_index.loc[targets].values)

    if others and len(all_elements) > pick:
        targets.append("others")
        values.append(int(frequency_index.iloc[pick:].sum()))

    fig, ax = plt.subplots(figsize=(max(6, len(targets) * 0.8), 4))
    ax.bar([str(t) for t in targets], values)
    ax.set_title(title_shot)
    ax.set_xlabel(column_name)
    ax.set_ylabel("Frequency")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    return fig


def correlation_view(df, numerical_columns=None):
    """Correlation heatmap for numerical columns only."""
    frame = df.copy()
    if numerical_columns is not None:
        numerical_columns = [c for c in numerical_columns if c in frame.columns]
        frame = frame[numerical_columns]
    numeric_frame = frame.select_dtypes(include=[np.number])
    fig, ax = plt.subplots(figsize=(max(5, numeric_frame.shape[1]), max(4, numeric_frame.shape[1] * 0.6)))
    if numeric_frame.shape[1] < 2:
        ax.set_title("Correlation view (numerical only)")
        msg = "Need at least 2 numerical columns for correlation"
        ax.text(0.5, 0.5, msg, ha="center", va="center")
        fig.tight_layout()
        return fig
    corr = numeric_frame.corr(numeric_only=True)
    im = ax.imshow(corr.values, aspect="auto")
    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.index)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticklabels(corr.index)
    ax.set_title("Correlation view (numerical only)")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    for i in range(len(corr.index)):
        for j in range(len(corr.columns)):
            ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.tight_layout()
    return fig


def trend_with_target(df, feature_column, target_column):
    """Show trend relation of a feature with the target variable."""
    if feature_column not in df.columns:
        raise ValueError(f"Unknown feature column: {feature_column}")
    if target_column not in df.columns:
        raise ValueError(f"Unknown target column: {target_column}")
    plot_df = df[[feature_column, target_column]].dropna()
    plot_df = plot_df.sort_values(by=feature_column)
    fig, ax = plt.subplots()
    ax.plot(plot_df[feature_column], plot_df[target_column], marker="o", linewidth=1)
    ax.set_title(f"Trend relation: {feature_column} vs {target_column}")
    ax.set_xlabel(feature_column)
    ax.set_ylabel(target_column)
    fig.tight_layout()
    return fig


def relation_plot(df, feature_column, target_column):
    """Plot relation of a feature with another feature/target."""
    if feature_column not in df.columns:
        raise ValueError(f"Unknown feature column: {feature_column}")
    if target_column not in df.columns:
        raise ValueError(f"Unknown target column: {target_column}")
    plot_df = df[[feature_column, target_column]].dropna()
    fig, ax = plt.subplots()
    ax.scatter(plot_df[feature_column], plot_df[target_column], alpha=0.7)
    ax.set_title(f"Relation: {feature_column} vs {target_column}")
    ax.set_xlabel(feature_column)
    ax.set_ylabel(target_column)
    fig.tight_layout()
    return fig
