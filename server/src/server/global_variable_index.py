# GLOBAL VARIABLE MANAGEMENT INDEX
import pandas as pd

DF = None # GLOBAL DATA FRAME VARIABLE

"""

"""

class DataHandle:
    '''
    Simple data handler object
    for taking the dataframe seting and  updating sequence
    '''
    def __init__(self):
        self.df = None

    def set(self, path):
        self.df = pd.read_csv(path)

    def get(self):
        return self.df # returning df


data_handle = DataHandle()  # global object for other references
