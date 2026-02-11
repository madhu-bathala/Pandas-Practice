import pandas as pd
import numpy as np

# With Series
s = pd.Series(np.random.randn(4))
print(s)

print("dtype", s.dtype)
print("index", s.index)
print("values", s.values)
print("shape", s.shape)
print("ndim", s.ndim)
print("size", s.size)
print("empty", s.empty)

print("--------------------------------------------------")

# with DataFrame
df = pd.DataFrame(np.random.randn(3,4), columns=list("ABCD"))
print(df)

print("dtypes", df.dtypes)
print("index", df.index)
print("values", df.values)
print("columns", df.columns)
print("shape", df.shape)
print("ndim", df.ndim)
print("size", df.size)
print("empty", df.empty)

# Series and Dataframe Methods
s = pd.Series(np.random.randn(10))
print(s)
print("head", s.head())
print("tail", s.tail(3))
print("info", s.info())
print("describe", s.describe())

data = {'Name':pd.Series(['Tom','James','Ricky','Vin','Steve','Smith','Jack']),
   'Age':pd.Series([25,26,25,23,30,29,23]),
   'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8])}
df = pd.DataFrame(data)
print(df)
print("head", df.head())
print("tail", df.tail())
print("info", df.info())
print("desc", df.describe())