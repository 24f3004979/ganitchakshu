# MAINFILE

import sys
from rich import print

# INTERNAL DEPENDENCY LOAD
from server.global_variable_index import DF
from server.data_handle import init_data 


RUN = True


def ignite():
    print('[yellow] VIZION CLI [/yellow]')
    
    # MAIN RUNNING LOOP
    while RUN:
        
        init_data() # initiates data set 
