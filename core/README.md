# CORE
A comprehensive documentation about core library utility and tools,
documenting library essential basics and its bare working mechanisms.

## 0.1 Data

A fundamental simplified object to handle dataset, uses pandas under the hood to handle dataset, you just need to vibe the new structure to interact with dataset and explore its all horizon,



**Foundational api endpoints**
+ `meta_information` : fetch simple columns dtype information
+ `X` : Feature data frame fetch
+ `y` : Target frame fetch

```python
from ganitchakshu.data import Data

data = Data(
    path='dataset_path',
    target='target_column'
)

data.meta_information # fetches meta information from dataset
```

