from core.data import Data
from time import sleep
from core.visual import Visual
import matplotlib.pyplot as plt

def main() -> None:


    data = Data(
        path='/home/madhav/workstation/Lab/experiment/data/csv/gaming.csv',
        target='EngagementLevel'
        )
    
    #data.meta_information()

    ploter = Visual(
        target_frame=data.X
    )
    
    data.meta_information()
    fig = ploter.freq_show('GameGenre')
    plt.show()
