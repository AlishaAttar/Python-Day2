#Electricity consumption analysis

import numpy as np
consumption=np.array([
    [2.1,1.8,1.5,2.8],
    [3.5,4.5,4.3,4.9],
    [6.9,9.6,6.6,6.7]
])

# max consumption
peak=np.max(consumption)
peak_hour=np.argmax(consumption)
print("pear consumption:",peak)
print("pear_hour:",peak_hour)

# avg 
print("avg con:",np.mean(consumption))
print("variation:",np.std(consumption))