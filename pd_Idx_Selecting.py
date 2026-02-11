import pandas as pd
import numpy as np

# .loc
index = ['a','b','c','d','e','f','g','h']
columns = ['A', 'B', 'C', 'D']
df = pd.DataFrame(np.random.randn(8, 4), index=index, columns=columns)
print(df)
print(df.loc[:, "B": "C"])
print(df.loc[:, ["B", "C"]])
print(df.loc[['a', 'b', 'c', 'd'], ['A', 'C']])

# .iloc
df = pd.DataFrame(np.random.randn(8, 4), columns=list("ABCD"))
print(df)
print(df.iloc[2])
print(df.iloc[2: 6])
print(df.iloc[[1,2,3,4], [1,2]])

# []

df = pd.DataFrame(np.random.randn(8, 4),
                  columns=list("ABCD"))
print(df["A"])
print(df[["A", "B"]])

