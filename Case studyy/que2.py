#import req lib
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Load the car_crashes dataset
crashes=sns.load_dataset('car_crashes')
print(crashes)

#1Create a NumPy array of total crashes from the dataset.
total=crashes['total'].to_numpy()
print("total crashes:",total[:10])


#2Create a Series for alcohol-related crashes (alcohol)
alcohol_series=pd.Series(crashes["alcohol"])
print("2. Alcohol Series(first 5 values)")
print(alcohol_series.head(),"\n")

#3Check for missing values and fill missing entries in not_distracted using the column mean.
missing_not_distracted=crashes['not_distracted'].isna().sum()
mean_not_distracted=crashes['not_distracted'].mean()
crashes['not_distracted']=crashes['not_distracted'].fillna(mean_not_distracted)
print("Missing values in 'not distracted':",missing_not_distracted)
print("Filled missing values with mean",mean_not_distracted,"\n")

#4.Select all rows where speeding rate is greater than median
median_speeding=crashes["speeding"].median()
high_speeding=crashes[crashes["speeding"]>median_speeding]
print("rows where speeding is > median(first 5 rows):")
print(high_speeding.head(),"\n")