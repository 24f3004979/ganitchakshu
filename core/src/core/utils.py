# UTILITY FUNCTIONS

'''
Contains internal utility functions
facilitating internal conflicts resolution,
with internal variable checks
'''
from rich import print # pritty printing :)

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