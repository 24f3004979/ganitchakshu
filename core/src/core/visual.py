# VISUALISATION UNIT
from copy import deepcopy

from core.log import log
from core.visualisation_utils import freq_plot


class Visual:
    """
    Handler for visualisation requests for target dataset,
    it can iterate for building simple visualisation elements
    for the target dataset.
    With meta information it would build automated dashboard about dataset
    frequency plot distribution insights and target relatioons,
    correlation plots for all overview about dataset.
    """

    def __init__(self, target_frame):
        self.df = deepcopy(target_frame)

    def freq_show(self, target_column):
        if not (target_column in list(self.df.columns)):
            log.info("Terminating visualization fall")
            raise ValueError("Wrong values passed")

        element = self.df[target_column]

        plt = freq_plot(
            element,
            target_column,
        )
        return plt  # TODO: Handle plots flow
