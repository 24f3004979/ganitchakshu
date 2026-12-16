# VISUALS HANDLE
'''
Utility set specialised for visualization functions,
With core foundational visualisation functions working
'''

import matplotlib.pyplot as plt


def build_plot(x,y, title:str):
    '''
    Builds simple plot with pyplot
    and returns the final object
    '''
    fig, ax = plt.subplots()
    ax.bar(
            x,
            y,
            )
    ax.set_title(title)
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
    if not(element.dtype == 'str'):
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
        figure = build_plot(targets, values, 'Frequency Plot')
        return figure
    # Others aggregation
    targets.append('others')
    values.append(
        frequency_index[pick:].sum() # sum of others
    )
    return build_plot(targets, values, 'Frequency plot')
