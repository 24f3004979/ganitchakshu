# VISUALISATION UNIT
from copy import deepcopy

from ganitchakshu.log import log
from ganitchakshu.visualisation_utils import (
    correlation_view,
    freq_plot,
    relation_plot,
    trend_with_target,
)


class Visual:
    """
    Handler for visualisation requests for a target dataset.

    Provides simple plotting utilities for:
    - numerical correlation view
    - frequency distributions (with binning overview for numericals)
    - trend relations with the target variable
    - relations with other dataset features
    """

    def __init__(self, target_frame):
        self.df = deepcopy(target_frame)

    def _require_column(self, target_column):
        if target_column not in self.df.columns:
            log.info("Terminating visualization fall")
            raise ValueError(f"Wrong values passed: {target_column}")

    def freq_show(
        self, target_column, bins=10, pick=5, others=False, plt_arguments=None
    ):
        """Frequency distribution / binning overview for a column."""
        self._require_column(target_column)
        return freq_plot(
            self.df[target_column],
            target_column,
            pick=pick,
            others=others,
            bins=bins,
            plt_arguments=plt_arguments,
        )

    def frequency_distribution(self, target_column, bins=10, pick=5, others=False):
        """Alias for frequency distribution and binning overview."""
        return self.freq_show(target_column, bins=bins, pick=pick, others=others)

    def correlation_view(self, numerical_columns=None):
        """Correlation view point for numerical columns only."""
        return correlation_view(self.df, numerical_columns=numerical_columns)

    def trend_with_target(self, feature_column, target_column):
        """Trend relation between a feature and the target variable."""
        self._require_column(feature_column)
        self._require_column(target_column)
        return trend_with_target(self.df, feature_column, target_column)

    def relation_with_feature(self, feature_column, other_feature):
        """Plot relation of one feature with another dataset feature."""
        self._require_column(feature_column)
        self._require_column(other_feature)
        return relation_plot(self.df, feature_column, other_feature)
