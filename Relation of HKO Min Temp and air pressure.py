#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Feb  2 16:51:00 2025

@author: shanwong
"""

# Import the python libaries
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

# Load the data to python
path='/Users/shanwong/Desktop/Python Mini Project/Estimating Tmin/'
data = np.genfromtxt(path+'Relation of HKO minimum temperature and air pressure.csv',skip_header=1, delimiter=',') 

# Extract the whole column to obtain the data
Date = data[:, 0] # All rows, 1st column
Pressure = data[:, 1] # All rows, 2nd column
Tmin= data[:, 4] # All rows, 5th column

# Shift the Pressure values to use the previous day's pressure
Prev_Day_Pressure = np.roll(Pressure, 1)

# Remove the first data point to avoid incorrect indexing
Prev_Day_Pressure = Prev_Day_Pressure[1:]
Tmin = Tmin[1:]

# Perform linear regression of air pressure against Tmin
fit = sm.OLS(Prev_Day_Pressure, sm.add_constant(Tmin)).fit()   #OLS means odinary least squares

# Plot a graph of air pressure against Tmin
fig, ax = plt.subplots()
ax.scatter (Tmin, Prev_Day_Pressure)

# Tidy the figure   
ax.set_xlabel('Minimum temperature [degC]')
ax.set_ylabel('Air pressure [hPa]')
ax.axline([0, fit.params[0]], slope=fit.params[1])   #First argument is a point on the line, here (0, beta0), slope = beta1 (y=mx+c)
ax.set_title('Plot of air pressure against minimum temperature in Hong Kong Observatory from 2000 to 2024')
plt.show()

# Compute the correlation
r = np.corrcoef(Tmin, Prev_Day_Pressure)[0, 1]
print('The correlation of air pressure and Tmin is:', r)
 
# Define a function to estimate Tmin based on a given air pressure
def Estimate_Tmin(Prev_Day_Pressure):
    # Rearrange the linear equation: Pressure = slope * Tmin + intercept
    # Solving for Tmin gives: Tmin = (Pressure - intercept) / slope
    Tmin = (Prev_Day_Pressure - fit.params[0]) / fit.params[1]
    return Tmin

# Calculate Minimum temperature based on the air pressure recorded in HKO:
Input_Pressure = 1020.5
Estimated_Tmin = Estimate_Tmin(Input_Pressure)
print('The minimum temperature is', Estimated_Tmin)

# Provide 99.7% confidence interval to provide a better estimate
setemp= np.std(Tmin)/np.sqrt(len(data))
uppertemp= np.mean(Estimated_Tmin)+ 3*setemp   # data are 95% when 2 standard errors away
lowertemp= np.mean(Estimated_Tmin)- 3*setemp   # data are 95% when 2 standard errors away
print("The 99.7% confidence interval for temperature data is:", lowertemp, uppertemp)


