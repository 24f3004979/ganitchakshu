from core.data import Data
from core.visual import Visual

def main() -> None:


    data = Data(
        path='/home/madhav/workstation/Lab/experiment/data/csv/gaming.csv',
        target='EngagementLevel'
        )
    
    #data.meta_information()

    ploter = Visual(
        target_frame=data.X
    )

    ploter.freq_show('GameGenre')

    print("Hello from core!")