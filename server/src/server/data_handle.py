# DATA HANDLE UNIT

'''

Simple data handler utilities,
with initial version loading based on pandas internal read_csv,
further versions would use the extensive use with url based fetchers,
data base pipelines for extracting dataset directly from source

'''
import pandas as pd

from server.global_variable_index import data_handle as dh
from server.interface import ask

def init_data():

    while True:
        path = ask('Data path')
        
        try:
            df = pd.read_csv(path)
            dh.set(df) # single handle policy

        except FileNotFoundError as e:
            print('incorrect path, try again or q for quiting program')
            continue
