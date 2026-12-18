import pandas as pd 
df=pd.read_csv("Pandas/sales.csv")
print(df)
#display first five records
print(df.head())
#display last five record
print(df.tail())
#rows and columns
print(df.shape)
#understand the column datatype and not null values
print(df.info())
#Statistical summary
print(df.describe())
#find unique value 
print((df["Category"].unique()))


#count the occurance of each category
print(df["Category"].value_counts())

#filter the products based on price >10000
ex_prod=df[df["Price"]>100]
print(ex_prod)

#Sort by product price
sorted_df=df.sort_values(
    by="Price",ascending=False
)
print(sorted_df)
