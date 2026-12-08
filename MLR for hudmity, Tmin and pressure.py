#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Feb  7 15:10:28 2025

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
RH= data[:, 6]  # All rows, 7th column

# Define bins and labels
bins = np.arange(0, 110, 10)  # Bin edges from 0 to 100 with steps of 10
labels = [f"{i+1}-{i+10}" for i in bins[:-1]]

# Use np.digitize to categorize humidity values
bin_indices = np.digitize(RH, bins, right=True) - 1

# Ensure indices are within the valid range
bin_indices = np.clip(bin_indices, 0, len(labels) - 1)

# Assign labels based on bin indices
categorized_humidity = [labels[i] for i in bin_indices]

# Display results
print(list(zip(RH, categorized_humidity)))

# Defining function to classify RH
def RH1(RH): return RH <= 10
def RH2(RH): return 10 < RH <= 20
def RH3(RH): return 20 < RH <= 30
def RH4(RH): return 30 < RH <= 40
def RH5(RH): return 40 < RH <= 50
def RH6(RH): return 50 < RH <= 60
def RH7(RH): return 60 < RH <= 70
def RH8(RH): return 70 < RH <= 80
def RH9(RH): return 80 < RH <= 90
def RH10(RH): return 90 < RH <= 100

# List of function calls in order
def categorize_RH(RH):
    if RH1(RH):
        return "Very Low (0-10%)"
    elif RH2(RH):
        return "Low (10-20%)"
    elif RH3(RH):
        return "Moderate Low (20-30%)"
    elif RH4(RH):
        return "Moderate (30-40%)"
    elif RH5(RH):
        return "Moderate High (40-50%)"
    elif RH6(RH):
        return "High (50-60%)"
    elif RH7(RH):
        return "Very High (60-70%)"
    elif RH8(RH):
        return "Extremely High (70-80%)"
    elif RH9(RH):
        return "Severe (80-90%)"
    elif RH10(RH):
        return "Extreme (90-100%)"
    else:
        return "Invalid RH value"

# Vectorizing the categorize_RH function
vectorized_categorize_RH = np.vectorize(categorize_RH)

categories = vectorized_categorize_RH(RH)
print(categories)

# Shift the Pressure values to use the previous day's pressure
Prev_Day_Pressure = np.roll(Pressure, 1)

# Remove the first data point to avoid incorrect indexing
Prev_Day_Pressure = Prev_Day_Pressure[1:]
Tmin = Tmin[1:]

# Perform mutiple linear regression of air pressure against Tmin and each relative humidity
fit_P1 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH1], axis=1))).fit()
fit_P2 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH2], axis=1))).fit()
fit_P3 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH3], axis=1))).fit()
fit_P4 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH4], axis=1))).fit()
fit_P5 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH5], axis=1))).fit()
fit_P6 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH6], axis=1))).fit()
fit_P7 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH7], axis=1))).fit()
fit_P8 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH8], axis=1))).fit()
fit_P9 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH9], axis=1))).fit()
fit_P10 = sm.OLS(Prev_Day_Pressure, sm.add_constant(np.stack([Tmin, RH10], axis=1))).fit()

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
Input_Pressure = 1011.5
Estimated_Tmin = Estimate_Tmin(Input_Pressure)
print('The minimum temperature is', Estimated_Tmin)

# Provide 99.7% confidence interval to provide a better estimate
setemp= np.std(Tmin)/np.sqrt(len(data))
uppertemp= np.mean(Estimated_Tmin)+ 3*setemp   # data are 95% when 2 standard errors away
lowertemp= np.mean(Estimated_Tmin)- 3*setemp   # data are 95% when 2 standard errors away
print("The 99.7% confidence interval for temperature data is:", lowertemp, uppertemp)