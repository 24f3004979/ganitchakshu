import matplotlib.pyplot as plt

from core.data import Data
from core.visual import Visual


def main() -> None:

    data = Data(
        path="/home/madhav/workstation/Lab/experiment/data/csv/gaming.csv",
        target="EngagementLevel",
    )
    pipe = data.build_impute_pipeline()
    print(data._meta)
    print(pipe)
