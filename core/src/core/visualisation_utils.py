# VISUALS HANDLE
'''
Utility set specialised for visualization functions,
With core foundational visualisation functions working
'''

import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

def build_plot(x,y, title:str, x_label, y_label):
    '''Builds the visualization unit with matplotlib
    native backend for simple visulization flow
    Alternative pandas can build plot through its naitve functions,
    but aggregating others would not be present there :)
    '''

    fig = Figure(figsize=(6,4), dpi=100)
    FigureCanvasAgg(fig) # for fig.show() call reference

    ax = fig.add_subplot(111)
    ax.plot(x, y, marker="o", linestyle="-", color="teal")
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)

    return fig

def freq_plot(
        element,
        column_name,
        pick=5,
        others=False,
        bins=None,
        plt_arguments=None):
    '''
    Builds the frequency plot
    + Takes value count
    + routes int for binning
    + takes top picks from aggregation
    + makes the final plot

    Inputs
    ------
    element : target series
    pick : top picks default 5
    others : separate bin for others category 
    bins : requried for numericals default 10 quantile
    plt_arguments : passed for pltter failing respectively
    '''
    if not(element.dytpe == 'str'):
        print("Neumerical route is not yet implemented")
        return None
    arguments = {}
    if not(plt_arguments is None):
        arguments = plt_arguments # handle Nones

    frequency_index = element.value_counts() # indexed internal about value count

    # Data pair picks
    all_elements = list(frequency_index.index)
    targets = all_elements[:pick]
    values = frequency_index[targets]

    title_shot = f'Frequency graph {column_name}'
    if 'title' in arguments:
        title_shot = arguments['title']

    if not(others):
        return build_plot(
            x=targets,
            y=values,
            title=title_shot,
            x_label='Elements',
            y_label='Count'
        )

    # Others aggregation
    targets.append('others')
    values.append(
        frequency_index[pick:].sum() # sum of others
    )
    return build_plot(
                x=targets,
                y=values,
                title=title_shot,
                x_label='Elements',
                y_label='Count'
            )

