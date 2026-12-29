# UTILITY FUNCTIONS

'''
Contains internal utility functions
facilitating internal conflicts resolution,
with internal variable checks
'''
from rich import print # pritty printing :)
from ganitchakshu.globals import IMPUTERS
from ganitchakshu.exceptions import WrongTemplate

def cardinality_check(target_column) -> bool:
    '''Runs simple total unique elements with total data length '''
    total_length = len(target_column)
    return (target_column.nunique() / total_length == 1.0)

# Name is legendry i know :)
def stamp(statement):
    '''
    simple formating for printing neat
    I just make good prints
    '''
    color_formating = {
        'h1' : 'yellow',
        'p' : 'blue'
    }

    print(f'+{'-'*10} [{color_formating['h1']}] {statement} [/{color_formating['h1']}] {'-'*10}+')

def hr():
    '''Makes simple line at once'''
    print(f'+{'='*20}+')

def br():
    print('\n')

def section(title:str, result):
    '''Scaffs a section with foundational UI options :)'''
    br()
    stamp(title)
    print(result())
    br()


def get_impute(imputation_name):
    '''Fetches imputation instance from the
    global indexing of imputation units
    fetches from global indexing for the element
    '''
    if imputation_name not in list(IMPUTERS.keys()):
        raise WrongTemplate
    return IMPUTERS[imputation_name]() # instantiated unit
