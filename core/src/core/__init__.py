from core.data import Data
from time import sleep
from core.visual import Visual
import matplotlib.pyplot as plt

def main() -> None:


    data = Data(
        path='/home/madhav/workstation/Lab/experiment/data/csv/flights.csv',
        target='Price'
        )
    
    #data.meta_information()

    # ploter = Visual(
    #     target_frame=data.X
    # )
    print(data._meta)

    # plt.show() failing with desktop gussed issue
