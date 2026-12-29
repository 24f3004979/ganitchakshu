# Architechture

Foundational decission documentation and technical flow of the application discussed into this path, with detailed road map about implementation from ideation part.

2-layer flow into all subunits object, through taking meta-units to use the subunits functions and state-management flow for working out the workflow, making simplification and breaking simple to follow along

## 0.1 DataSet

Handle require to work with dataset, have to mantain the meta-information extracts from the dataset,
core dataset workflow would insist of building feature target splits, to fit into core workflow,

We would have 2 layer abstraction from foundational pandas workflow functions for handling direct pandas based operation and dataset object inspects the underlying objects state for its work.

`Dataset -> pd_handle` working into sync with state change workflow for managing the dataset

**Finish for this unit looks as**
+ It can handle basic datasets with all types
+ Makes foundational numerical-string cleaning
+ Takes meta_data from dataset

## 0.2 Visualization

Using matplotlib internal figure and plots based organization for managing dispatching plots,
each ploting call initiates the window into sequence from main file,

later report generation based functions would call for a whole bunch build call for figures,
Reading the figure object, we can iterate to build multiple figures into one window through processing through them all, and saving them on call,

We can design a good visualization flow, not to over engineer at the starting but something that could work to present the asked visualization enough

With pre-loaded template and simple designed flow, we want the plots to be intuitive at all :)
