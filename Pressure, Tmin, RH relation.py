#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct 21 23:02:57 2025

@author: shanwong
"""
# Import the python libraries
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from mpl_toolkits.mplot3d import Axes3D

# Load the data to python
path = '/Users/shanwong/Desktop/Python Mini Project/'
data = np.genfromtxt(path + 'Relation of HKO minimum temperature and air pressure.csv', skip_header=1, delimiter=',') 

# Extract the whole column in data
Date = data[:, 0] # All rows, 1st column
Pressure = data[:, 1] # All rows, 2nd column
Tmax = data[:, 2] # All rows, 3rd column
Tmin = data[:, 4] # All rows, 5th column
RH = data[:, 6] # All rows, 7th column

# Create a comprehensive forecasting visualization
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Subplot 1: Pressure vs Tmin with regression
axes[0,0].scatter(Tmin, Pressure, alpha=0.6, s=20)
axes[0,0].set_xlabel('Minimum Temperature [°C]')
axes[0,0].set_ylabel('Air Pressure [hPa]')
axes[0,0].set_title('Pressure vs Min Temperature')
axes[0,0].grid(True, alpha=0.3)

# Subplot 2: RH vs Tmin with regression
axes[0,1].scatter(Tmin, RH, alpha=0.6, s=20, color='orange')
axes[0,1].set_xlabel('Minimum Temperature [°C]')
axes[0,1].set_ylabel('Relative Humidity [%]')
axes[0,1].set_title('RH vs Min Temperature')
axes[0,1].grid(True, alpha=0.3)

# Subplot 3: Pressure vs RH colored by Tmin
sc3 = axes[1,0].scatter(Pressure, RH, c=Tmin, cmap='coolwarm', alpha=0.7, s=20)
axes[1,0].set_xlabel('Air Pressure [hPa]')
axes[1,0].set_ylabel('Relative Humidity [%]')
axes[1,0].set_title('Pressure vs RH (colored by Min Temperature)')
axes[1,0].grid(True, alpha=0.3)
plt.colorbar(sc3, ax=axes[1,0]).set_label('Min Temp [°C]')

# Subplot 4: Forecasting example
# Use multiple linear regression for prediction
xdata = np.column_stack([Pressure, RH])
fit_mlr = sm.OLS(Tmin, sm.add_constant(xdata)).fit()

# Create prediction grid
pressure_range = np.linspace(np.min(Pressure), np.max(Pressure), 20)
rh_range = np.linspace(np.min(RH), np.max(RH), 20)
P_grid, RH_grid = np.meshgrid(pressure_range, rh_range)

# Predict temperatures
T_pred = fit_mlr.predict(sm.add_constant(np.column_stack([P_grid.ravel(), RH_grid.ravel()])))
T_pred_grid = T_pred.reshape(P_grid.shape)

# Plot contour
contour = axes[1,1].contourf(P_grid, RH_grid, T_pred_grid, levels=20, cmap='coolwarm')
axes[1,1].set_xlabel('Air Pressure [hPa]')
axes[1,1].set_ylabel('Relative Humidity [%]')
axes[1,1].set_title('Forecasted Min Temperature [°C]\nBased on Pressure and RH')
plt.colorbar(contour, ax=axes[1,1]).set_label('Predicted Min Temp [°C]')

plt.tight_layout()
plt.show()