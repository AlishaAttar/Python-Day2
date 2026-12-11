#sales analysis

import numpy as np

#rows represent products and column represents the day
sales=np.array([
    [100,120,150,130,160],
    [80,95,84,57,69],
    [200,250,156,270,203],
])
products=np.array(["Laptop","headphone","Mobile"])

#total sales per product
tot_sales=sales.sum(axis=1)
print(tot_sales)

#total sales per day
dtot_sales=sales.sum(axis=0)
print(dtot_sales)

#sales analysis

import numpy as np

#rows represent products and column represents the day
sales=np.array([
    [100,120,150,130,160],
    [80,95,84,57,69],
    [200,250,156,270,203],
])
products=np.array(["Laptop","headphone","Mobile"])

#total sales per product
tot_sales=sales.sum(axis=1)
print(tot_sales)

#total sales per day
dtot_sales=sales.sum(axis=0)
print(dtot_sales)

# avg sales per days
day_avg=sales.mean(axis=0)
print(day_avg)

#best selling prod
print("Best selling product:",products[np.argmax(tot_sales)])