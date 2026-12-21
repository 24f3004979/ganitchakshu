# DATA
'''Foundational object to handle dataset,
using pandas api inside for building meta information
about dataset and building the core workflow required for handling dataset'''

# dataset
"""
Fundamental dataset object
+ Internal report generation
+ null reporting
+ internal dataset separation logic

refactoring dataset unit
"""

from pathlib import Path

import pandas as pd
from scipy.stats import pearsonr
import numpy as np

from core.exceptions import WrongPathPassed
from core.utils import cardinality_check, section
from core.log import log


class Data:
    """
    Meta handler for dataset
    Takes down dataset into features and target format

    + Meta information
    + visualization information fetching endpoints
    + cleaning helpers
    """

    def __init__(self, path: str, target=None) -> None:
        self.path: str
        self._meta: dict[str, list[str]]

        if not (Path(path).is_file()):
            raise WrongPathPassed

        # Internal variable declaration
        self.path = path
        self.target_name = target

        # Internal initiation for feature and target
        df = pd.read_csv(path)
        
        self.y = df[target]
        self.X = df.drop(columns=target)

        # Internal representation of the meta information

        # BUG : WIth fetch information while using different dataset
        self._meta = self.__fetch_information()

    def meta_information(self):  # tested 
        '''Builds a comprehensive report for dataset
        + Using pandas comprehensive dataset reporting
        + some foundational statistics formating'''
        df = pd.read_csv(self.path)

        section(
            title='Head inspection',
            result=df.head
        )

        section(
            title='Data Information',
            result=df.info
        )

        section(
            title='Null inspection',
            result=df.isna().sum
        )

    def __fetch_information(self) -> dict[str, list[str]]:  # New bug reported with initiation sequence
        """
        Separates clumns with data types
        and builds meta dictionary
        """
        categoricals = []
        numericals = []
        identifier = []

        df = pd.read_csv(self.path)
        
        # Ignoring nulls for this run
        df = df.dropna()

        columns = list(df.columns)
        # targeted column from the core dataset
        target_column = df[self.target_name]

        for col in columns:
            feature_column = df[col]
            dtype = feature_column.dtype
            
            print(f"Feature column check {feature_column}")

            if dtype == "int64":
                # Check if cardinality is strictly 1.0
                card_check = cardinality_check(feature_column)

                print(f"Card check response : {card_check}")
                # Pearson correlation check validation logic
                if card_check:
                    # BREAK POINT : place where everything breaks down for this perticular pipeline
                    print(f"Before failiour starts")
                    # converting feature column into numpy matrix
                    feature_column = np.array(feature_column)
                    print(feature_column, target_column)
                    r, p_value = pearsonr(feature_column, target_column)
                    r, p_value = float(r), float(p_value)
                    if (p_value < 0.5) and (abs(r) > 0.3):
                        numericals.append(col)
                    else:
                        identifier.append(col)  # identifier element
                else:
                    pass
            elif dtype in ["int64", "float64"]:
                numericals.append(col)
            elif dtype == "str":
                # CARDINALITY CHECK REQUIRED BEFORE GOING INTO CATEGORICAL DATASET
                card_check = cardinality_check(feature_column)
                if card_check:
                    identifier.append(col)
                    continue  # next iteration
                categoricals.append(col)

        # Final inspection of information fetch
        print(f"categorical : {categoricals}, with numerical : {numericals}")

        return {
            "categorical": categoricals,
            "numerical": numericals,
            "identifier": identifier,
        }
