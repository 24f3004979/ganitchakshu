# Usage Guide V.0.1

Tool could be used for ultimate fundamental Exploration of dataset, ranging foundational imputation workflow, along with building simple visualization from the dataset, consisting target relations and interrelation of datasets.

## Data

Foundational object for handling dataset, helps into building imputation pipeline, and take foundational information of dataset through `pandas` api.

```python
from ganitchakshu.data import Data

data = Data(
    path='<your_dataset.csv>',
    target='<target_column_name>'
)

# Builds the meta information overview through pandas
data.meta_information()

# with no imputation template 
imputation_pipe = data.build_impute_pipeline()

X = data.X
X = imputation_pipe.fit_transform(imputation_pipe)
```

### meta_inforamation

Takes simple printing from pandas information api, makes simple prints of those info, head, inspection

### `build_impute_pipe`

If no template is passed [ currently only takes simple imputer ]

makes median imputation for numerical and most frequent for categorical values


## Visual

visualization tool for the dataset, makes simple visual for the dataset, taking simple relation plot and target tracing.

1. freq_show : makes the frequency plot for target column 
2. correlation_view : makes correlation matrix of numerical dataset
3. trend_with_target : shows relation of two columns
