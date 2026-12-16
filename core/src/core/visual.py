# VISUALISATION UNIT

from core.visualisation_utils import freq_plot

class Visual:
    '''
    Handler for visualisation requests for target dataset,
    it can iterate for building simple visualisation elements
    for the target dataset.
    '''
    def __init__(self, target_frame):
        self.df = target_frame

    def freq_show(self, target_column):
        if not(target_column in list(self.df.columns)):
            print("Target not found raise error")
            return None

        element = self.df[target_column]
        print(f'Type inspection of target colm : {element}')


        plt = freq_plot(
            element,
            target_column,
        )
        return plt  # TODO: Handle plots flow 
        
