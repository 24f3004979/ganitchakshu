# BUGS indexing

1. Problem with core Data initiation function [15-12-2026]

With internal logic for initiating the `__fetch_information` is crashing the main function,
Internal functions are wrongly making separation and droping without logs, making ambiguis run.

- Solo visualization pipeline is working with figure generation
- Core data representation is failing
- Need to fix the core data representation unit with loging mechanism to work along with it

---

## Fixing data structure representation unit

+ Core issue with the __fetch_information function
+ Using No encoded target variable is making all thing seem broke :)
+ Subploting is also failing [ Might be window manager issues ]
+ Refactoring the next version of feature_informmation

Final fix conclusion : It was issue with not checking target feature, but working well for numerical dataset,
    Core module need to add the check and report user for first running the preprocessing and maping sequences for the dataset,
    in order to impplement the data structure into main frame
