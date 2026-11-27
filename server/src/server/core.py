#  CORE WORKFLOW FILE BUILD
import pandas as pd

class DataHandle:
    """
    Simple dataset handler object,

    - Path handle
    - dype listing
    - state management [+]  # required to make

    - relation exploit
    """
    def __init__(self, path:str):
        try:
            df = pd.read_csv(path)
            self.df = df # data frame initiation
        except FileNotFoundError as e:
            raise Exception("WRONG FILE NAME PROVIDED")

        # Internal dtype indeixing
        
        numerical = []
        categorical = []

        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                numerical.append(col)
                continue
            categorical.append(col) # INFO: Needs to be validated once

        self.dtype_index = {
            'numerical' : numerical,
            'categorical': categorical
        }