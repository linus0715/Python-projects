#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb  3 14:15:30 2025

@author: shanwong
"""

# Import the python libaries
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Load the data to python
path='/Users/shanwong/Desktop/Python Mini Project/'
data = np.genfromtxt(path+'Relation of HKO minimum temperature and air pressure.csv',skip_header=1, delimiter=',') 

# Extract the whole column to obtain the data
Precip= data[:, 8] # All rows, 9th column

# Remove bad data
bad_data = np.any(np.isnan(data), axis=1)   
Precip = Precip[~bad_data] 

# Declare arrays to store the results
Precip2 = np.zeros(len(Precip) - 1)

# Add the precipitation of today and previous day
for i in range(1, len(Precip)):   
  Precip2[i-1]= Precip[i-1]+Precip[i]   

# Fit the gamma distribution to the data
gamma= shape, loc, scale = stats.gamma.fit(Precip2)

# Plot the histogram and gamma distribution of extended winter precipitation
fig, ax = plt.subplots()
plt.hist(Precip2, np.arange(0,800,10),density=True)   # Density histogram to show the gamma distribution curve
plt.plot(np.arange(0, 641,10),gamma)

# Tidy the figure   
ax.set_xlabel('Precipitation [mm]')
ax.set_ylabel('probability')
ax.set_title('Plot of gamma distribution of HKO precipitation data')
ax.legend([" gamma distribution fit", "precipitation"])
plt.show()

# The last data is where the precipitation at highest record in 2023
# Probability of exceeding 2024 record
Pexceed= 1- stats.gamma.cdf(np.max(Precip2), shape, loc=loc, scale=scale)
# Return period is defined as 1/p
Return_period= 1/Pexceed   

