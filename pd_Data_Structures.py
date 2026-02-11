# Pandas support mainly two data structures
# 1. Series ---> 1 dim ---> Immutable
# 2. DataFrame ---> 2 dim ---> Mutable

import pandas as pd

data = ["Steve", "35", "Male", "3.5"]
series = pd.Series(data, ["Name", "Age", "Gender", "Rating"])
print(series)

data = {
   'Name': ['Steve', 'Lia', 'Vin', 'Katie'],
   'Age': [32, 28, 45, 38],
   'Gender': ['Male', 'Female', 'Male', 'Female'],
   'Rating': [3.45, 4.6, 3.9, 2.78]
}

data_frame = pd.DataFrame(data)
print(data_frame)
