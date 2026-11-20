# INTERFACE INTERACTION UTILITIES

'''
Interface objects

Simply initiating the flow and ending the program with exit if user types for quit
Taking responses or running routine global variable setting sequennce

Ideas forbidden for some time
needs refinement and very basic workflow working which really needs automation

Needs to define the actual flow with interface units
'''
import sys


def ask(prompt:str) -> str:
    '''
    Asks question to user
    and returns the response thats if :)
    '''
    response = str(input(f'Enter {prompt} :'))
    if response == 'q':
        sys.exit(0) # terminating program
    return response.strip()
