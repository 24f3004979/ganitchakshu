import matplotlib.pyplot as plt

from core.data import Data
from core.visual import Visual


def main() -> None:

    data = Data(
        path="/home/madhav/Data_preprocessing_V2.csv",
        target="Salary",
    )
    pipe = data.build_impute_pipeline()

    print(data._meta)
    visual = Visual(
        data.X
    )

    # Visualization showcase
    f = visual.freq_show(
        target_column='Department'
    )
    f.show()

    g = visual.correlation_view(
        data._meta[
            'numerical'
        ]
    )
    g.show()

    target_flow = visual.trend_with_target(
        feature_column='Projects',
        target_column='Experience'
    )

    target_flow.show()

    plt.show()
