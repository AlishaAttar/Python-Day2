import pandas as pd 
df=pd.read_csv("Pandas/sales.csv")
print(df)
#display first five records
print(df.head())
#display last five record
print(df.tail())
#rows and columns
print(df.shape)