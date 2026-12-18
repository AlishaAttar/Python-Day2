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