import pandas as pd

# NumericIndex
data = {
   'Name': ['Steve', 'Lia', 'Vin', 'Katie'],
   'Age': [32, 28, 45, 38],
   'Gender': ['Male', 'Female', 'Male', 'Female'],
   'Rating': [3.45, 4.6, 3.9, 2.78]
}
num_index = pd.DataFrame(data)
print(num_index.index.dtype)

# CategoricalIndex
categories = pd.CategoricalIndex(['a', 'b', 'a', 'c'])
cat_index = pd.DataFrame({"col1": [50, 60, 70, 80],
                   "col2": [1, 3, 5, 8]},
                  index=categories)
print(cat_index)
print(cat_index.index.dtype)

# IntervalIndex
interval_index = pd.interval_range(start=10, end=14)
data_frame = pd.DataFrame({"col1": [1, 2, 3, 4],
                           "col2": [1, 3, 5, 8]},
                          index=interval_index)
print(data_frame)
print(data_frame.index.dtype)

# MultiIndex
arrays = [[1, 1, 2, 2], ["red", "blue", "red", "blue"]]
multi_idx = pd.MultiIndex.from_arrays(arrays, names=("number", "color"))
print(multi_idx)

df = pd.DataFrame({"col1": [1, 2, 3, 4],
                   "col2": [1, 3, 5, 8]},
                  index=multi_idx)
print(df)
print(df.index.dtype)

# DatetimeIndex
date_time_idx = pd.DatetimeIndex(["2020-01-01 10:00:00", "2020-02-01 11:00:00"])
df = pd.DataFrame({"col1": [1, 2],
                   "col2": [1, 3]},
                  index=date_time_idx)
print(df)
print(df.index.dtype)

# TimedeltaIndex
time_delta_idx = pd.TimedeltaIndex(['0 days', '1 days', '2 days'])
df = pd.DataFrame({"col1": [1, 2, 3],
                  "col2": [1, 3, 3]},
                  index=time_delta_idx)
print(df)
print(df.index.dtype)

# PeriodIndex
period_idx = pd.PeriodIndex(['2020Q1', '2024Q3'], freq='Q')
df = pd.DataFrame({"col1": [1, 2],
                   "col2": [1, 3]},
                  index=period_idx)
print(df)
print(df.index.dtype)