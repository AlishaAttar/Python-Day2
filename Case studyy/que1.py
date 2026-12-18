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