#import req lib
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Load the tips dataset
tips=sns.load_dataset('tips')
print(tips)


#Q1.Extract total_bill and tip as NumPy arrays.
total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()
print("Numpy array -total_bill:\n",total_bill_np[:10])
print("Numpy array-tip:\n",tip_np[:10])

#2.Detect missing val in tip and total bills
missing_total_bill=tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()
print("\n Missing total bill values:",missing_total_bill)
print("\n missing tips:",missing_tip)

#3Fill missing tip with the median.
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)
print("\nMedian tip:",median_tip)
print("\n Missing val after filling:",tips['tip'].isna())

#4.Rank customers by tip percentage.
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)
print("\n top 5 ranked customers by tip percentage")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

#5 scatter plot
plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('total bill($)')
plt.ylabel('tip($)')
plt.title('Scatter plot:total bill vs tip')
plt.grid(True)
plt.show()