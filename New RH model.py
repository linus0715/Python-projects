#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct 21 23:28:25 2025

@author: shanwong
"""

# Import the python libraries
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from mpl_toolkits.mplot3d import Axes3D

# Load the data to python
path = '/Users/shanwong/Desktop/Python Mini Project/Estimating Tmin/'
data = np.genfromtxt(path + 'Relation of HKO minimum temperature and air pressure.csv', skip_header=1, delimiter=',') 

# Extract the whole column in data
Date = data[:, 0] # All rows, 1st column
Pressure = data[:, 1] # All rows, 2nd column
Tmax = data[:, 2] # All rows, 3rd column
Tmin = data[:, 4] # All rows, 5th column
RH = data[:, 6] # All rows, 7th column

# Define the specific intervals you provided
common_pressures = [(990,995), (995,1000), (1000, 1005), (1005,1010),(1010, 1015), 
                   (1015, 1020), (1020, 1025), (1025, 1030), (1030, 1035), (1035, 1040)]
common_rh = [(30,40), (40,50), (50, 60), (60 ,70), (70, 80), (80, 90), (90, 100)]

# Create main comprehensive visualization
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Create pressure centers from your specific ranges
pressure_centers = [(p[0] + p[1]) / 2 for p in common_pressures]
rh_centers = [(rh[0] + rh[1]) / 2 for rh in common_rh]
rh_colors = ['red', 'orange', 'yellow', 'lightgreen', 'lightblue', 'blue', 'purple']

# Subplot 1: Pressure vs Tmin with RH categories (using your intervals)
for i, rh_range in enumerate(common_rh):
    rh_mask = (RH >= rh_range[0]) & (RH < rh_range[1])
    
    # Calculate mean Tmin for each pressure bin
    tmin_means = []
    tmin_stds = []
    valid_pressure_centers = []
    
    for j, p_range in enumerate(common_pressures):
        pressure_mask = (Pressure >= p_range[0]) & (Pressure < p_range[1]) & rh_mask
        if np.sum(pressure_mask) > 0:  # Only if we have data points
            tmin_means.append(np.mean(Tmin[pressure_mask]))
            tmin_stds.append(np.std(Tmin[pressure_mask]))
            valid_pressure_centers.append(pressure_centers[j])
    
    # Only plot if we have at least 2 data points
    if len(valid_pressure_centers) > 1:
        axes[0,0].plot(valid_pressure_centers, tmin_means, 
                      marker='o', linewidth=2, markersize=6, 
                      color=rh_colors[i], label=f'RH {rh_range[0]}-{rh_range[1]}%')
        # Add error bars - ensure arrays are properly aligned
        if len(tmin_stds) == len(tmin_means) == len(valid_pressure_centers):
            axes[0,0].fill_between(valid_pressure_centers, 
                                  np.array(tmin_means) - np.array(tmin_stds),
                                  np.array(tmin_means) + np.array(tmin_stds),
                                  alpha=0.2, color=rh_colors[i])

axes[0,0].set_xlabel('Air Pressure [hPa]')
axes[0,0].set_ylabel('Minimum Temperature [°C]')
axes[0,0].set_title('Min Temperature vs Pressure\nby Specific RH Intervals')
axes[0,0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
axes[0,0].grid(True, alpha=0.3)

# Subplot 2: Pressure vs Tmax with RH categories
for i, rh_range in enumerate(common_rh):
    rh_mask = (RH >= rh_range[0]) & (RH < rh_range[1])
    
    # Calculate mean Tmax for each pressure bin
    tmax_means = []
    tmax_stds = []
    valid_pressure_centers = []
    
    for j, p_range in enumerate(common_pressures):
        pressure_mask = (Pressure >= p_range[0]) & (Pressure < p_range[1]) & rh_mask
        if np.sum(pressure_mask) > 0:
            tmax_means.append(np.mean(Tmax[pressure_mask]))
            tmax_stds.append(np.std(Tmax[pressure_mask]))
            valid_pressure_centers.append(pressure_centers[j])
    
    # Only plot if we have at least 2 data points
    if len(valid_pressure_centers) > 1:
        axes[0,1].plot(valid_pressure_centers, tmax_means, 
                      marker='s', linewidth=2, markersize=6,
                      color=rh_colors[i], label=f'RH {rh_range[0]}-{rh_range[1]}%')
        # Add error bars - ensure arrays are properly aligned
        if len(tmax_stds) == len(tmax_means) == len(valid_pressure_centers):
            axes[0,1].fill_between(valid_pressure_centers, 
                                  np.array(tmax_means) - np.array(tmax_stds),
                                  np.array(tmax_means) + np.array(tmax_stds),
                                  alpha=0.2, color=rh_colors[i])

axes[0,1].set_xlabel('Air Pressure [hPa]')
axes[0,1].set_ylabel('Maximum Temperature [°C]')
axes[0,1].set_title('Max Temperature vs Pressure\nby Specific RH Intervals')
axes[0,1].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
axes[0,1].grid(True, alpha=0.3)

# Subplot 3: Heatmap of Tmin for pressure-RH combinations
tmin_matrix = np.full((len(common_rh), len(common_pressures)), np.nan)
tmax_matrix = np.full((len(common_rh), len(common_pressures)), np.nan)
data_count_matrix = np.full((len(common_rh), len(common_pressures)), 0)

for i, rh_range in enumerate(common_rh):
    for j, p_range in enumerate(common_pressures):
        data_mask = (Pressure >= p_range[0]) & (Pressure < p_range[1]) & \
                   (RH >= rh_range[0]) & (RH < rh_range[1])
        n_points = np.sum(data_mask)
        data_count_matrix[i, j] = n_points
        
        if n_points > 0:
            tmin_matrix[i, j] = np.mean(Tmin[data_mask])
            tmax_matrix[i, j] = np.mean(Tmax[data_mask])

# Plot Tmin heatmap
im1 = axes[1,0].imshow(tmin_matrix, cmap='coolwarm', aspect='auto', 
                      extent=[min(pressure_centers), max(pressure_centers), 
                              max(rh_centers), min(rh_centers)])
axes[1,0].set_xlabel('Air Pressure [hPa]')
axes[1,0].set_ylabel('Relative Humidity [%]')
axes[1,0].set_title('Average Min Temperature Heatmap\nby Pressure-RH Combinations')
axes[1,0].set_xticks(pressure_centers)
axes[1,0].set_xticklabels([f'{p:.0f}' for p in pressure_centers], rotation=45)
axes[1,0].set_yticks(rh_centers)
axes[1,0].set_yticklabels([f'{rh:.0f}' for rh in rh_centers])

# Add temperature values to heatmap (only where we have sufficient data)
for i in range(len(common_rh)):
    for j in range(len(common_pressures)):
        if data_count_matrix[i, j] >= 3:  # Only label if we have at least 3 data points
            axes[1,0].text(pressure_centers[j], rh_centers[i], f'{tmin_matrix[i, j]:.1f}',
                          ha='center', va='center', fontweight='bold', fontsize=8)

plt.colorbar(im1, ax=axes[1,0]).set_label('Min Temperature [°C]')

# Subplot 4: Heatmap of Diurnal Temperature Range
range_matrix = tmax_matrix - tmin_matrix
im2 = axes[1,1].imshow(range_matrix, cmap='YlOrRd', aspect='auto',
                      extent=[min(pressure_centers), max(pressure_centers), 
                              max(rh_centers), min(rh_centers)])
axes[1,1].set_xlabel('Air Pressure [hPa]')
axes[1,1].set_ylabel('Relative Humidity [%]')
axes[1,1].set_title('Diurnal Temperature Range Heatmap\n(Max - Min Temperature)')
axes[1,1].set_xticks(pressure_centers)
axes[1,1].set_xticklabels([f'{p:.0f}' for p in pressure_centers], rotation=45)
axes[1,1].set_yticks(rh_centers)
axes[1,1].set_yticklabels([f'{rh:.0f}' for rh in rh_centers])

# Add range values to heatmap (only where we have sufficient data)
for i in range(len(common_rh)):
    for j in range(len(common_pressures)):
        if data_count_matrix[i, j] >= 3:
            axes[1,1].text(pressure_centers[j], rh_centers[i], f'{range_matrix[i, j]:.1f}',
                          ha='center', va='center', fontweight='bold', fontsize=8)

plt.colorbar(im2, ax=axes[1,1]).set_label('Temperature Range [°C]')

plt.tight_layout()
plt.show()

# Create additional specialized plots
fig2, axes2 = plt.subplots(2, 2, figsize=(16, 12))

# Plot 1: 3D Surface plot of Tmin (only where we have data)
ax1 = fig2.add_subplot(2, 2, 1, projection='3d')
X, Y = np.meshgrid(pressure_centers, rh_centers)

# Create a mask for valid data points
valid_mask = ~np.isnan(tmin_matrix)
if np.sum(valid_mask) > 0:
    surf1 = ax1.plot_surface(X, Y, tmin_matrix, cmap='coolwarm', alpha=0.8)
    ax1.set_xlabel('Pressure [hPa]')
    ax1.set_ylabel('RH [%]')
    ax1.set_zlabel('Min Temp [°C]')
    ax1.set_title('3D Surface: Min Temperature\nvs Pressure and RH')
    fig2.colorbar(surf1, ax=ax1, shrink=0.5, aspect=20)
else:
    ax1.text(0.5, 0.5, 'Insufficient data\nfor 3D surface', 
             ha='center', va='center', transform=ax1.transAxes)
    ax1.set_title('3D Surface: Insufficient Data')

# Plot 2: 3D Surface plot of Tmax
ax2 = fig2.add_subplot(2, 2, 2, projection='3d')
valid_mask_max = ~np.isnan(tmax_matrix)
if np.sum(valid_mask_max) > 0:
    surf2 = ax2.plot_surface(X, Y, tmax_matrix, cmap='hot', alpha=0.8)
    ax2.set_xlabel('Pressure [hPa]')
    ax2.set_ylabel('RH [%]')
    ax2.set_zlabel('Max Temp [°C]')
    ax2.set_title('3D Surface: Max Temperature\nvs Pressure and RH')
    fig2.colorbar(surf2, ax=ax2, shrink=0.5, aspect=20)
else:
    ax2.text(0.5, 0.5, 'Insufficient data\nfor 3D surface', 
             ha='center', va='center', transform=ax2.transAxes)
    ax2.set_title('3D Surface: Insufficient Data')

# Plot 3: Contour plot of Tmin (only where we have sufficient data)
if np.sum(~np.isnan(tmin_matrix)) >= 4:  # Need at least 4 points for contours
    contour1 = axes2[1,0].contourf(X, Y, tmin_matrix, levels=20, cmap='coolwarm')
    axes2[1,0].set_xlabel('Pressure [hPa]')
    axes2[1,0].set_ylabel('RH [%]')
    axes2[1,0].set_title('Min Temperature Contours\nby Pressure and RH')
    plt.colorbar(contour1, ax=axes2[1,0]).set_label('Min Temp [°C]')
    
    # Add contour labels
    C1 = axes2[1,0].contour(X, Y, tmin_matrix, levels=10, colors='black', linewidths=0.5)
    axes2[1,0].clabel(C1, inline=True, fontsize=8, fmt='%.1f°C')
else:
    axes2[1,0].text(0.5, 0.5, 'Insufficient data\nfor contour plot', 
                   ha='center', va='center', transform=axes2[1,0].transAxes)
    axes2[1,0].set_title('Min Temperature: Insufficient Data')

# Plot 4: Contour plot of Diurnal Range
if np.sum(~np.isnan(range_matrix)) >= 4:
    contour2 = axes2[1,1].contourf(X, Y, range_matrix, levels=15, cmap='YlOrRd')
    axes2[1,1].set_xlabel('Pressure [hPa]')
    axes2[1,1].set_ylabel('RH [%]')
    axes2[1,1].set_title('Diurnal Temperature Range Contours')
    plt.colorbar(contour2, ax=axes2[1,1]).set_label('Temp Range [°C]')
    
    # Add contour labels
    C2 = axes2[1,1].contour(X, Y, range_matrix, levels=8, colors='black', linewidths=0.5)
    axes2[1,1].clabel(C2, inline=True, fontsize=8, fmt='%.1f°C')
else:
    axes2[1,1].text(0.5, 0.5, 'Insufficient data\nfor contour plot', 
                   ha='center', va='center', transform=axes2[1,1].transAxes)
    axes2[1,1].set_title('Diurnal Range: Insufficient Data')

plt.tight_layout()
plt.show()

# Print detailed forecasting table
print("="*90)
print("DETAILED FORECASTING TABLE - SPECIFIC PRESSURE AND RH INTERVALS")
print("="*90)
print(f"{'Pressure':<12} {'RH':<12} {'Data Points':<12} {'Avg Tmin':<12} {'Avg Tmax':<12} {'Temp Range':<12}")
print("-" * 90)

# Calculate statistics for each combination
for p_range in common_pressures:
    for rh_range in common_rh:
        data_mask = (Pressure >= p_range[0]) & (Pressure < p_range[1]) & \
                   (RH >= rh_range[0]) & (RH < rh_range[1])
        n_points = np.sum(data_mask)
        
        if n_points > 0:
            actual_tmin = np.mean(Tmin[data_mask])
            actual_tmax = np.mean(Tmax[data_mask])
            actual_range = actual_tmax - actual_tmin
            
            print(f"{p_range[0]:.0f}-{p_range[1]:.0f}hPa  {rh_range[0]:.0f}-{rh_range[1]:.0f}%    {n_points:<12} "
                  f"{actual_tmin:<11.1f}°C {actual_tmax:<11.1f}°C {actual_range:<11.1f}°C")

print("\n" + "="*90)
print("DATA AVAILABILITY SUMMARY:")
print("="*90)

# Count how many combinations have data
total_combinations = len(common_pressures) * len(common_rh)
combinations_with_data = np.sum(data_count_matrix > 0)
combinations_with_sufficient_data = np.sum(data_count_matrix >= 5)

print(f"Total pressure-RH combinations: {total_combinations}")
print(f"Combinations with any data: {combinations_with_data}")
print(f"Combinations with ≥5 data points: {combinations_with_sufficient_data}")
print(f"Data coverage: {combinations_with_data/total_combinations*100:.1f}%")

# Show most populated combinations
print("\nMost populated pressure-RH combinations:")
top_combinations = []
for i, rh_range in enumerate(common_rh):
    for j, p_range in enumerate(common_pressures):
        if data_count_matrix[i, j] > 0:
            top_combinations.append((p_range, rh_range, data_count_matrix[i, j], 
                                   tmin_matrix[i, j], tmax_matrix[i, j]))

# Sort by data count and show top 10
top_combinations.sort(key=lambda x: x[2], reverse=True)
for i, (p_range, rh_range, count, tmin, tmax) in enumerate(top_combinations[:10]):
    print(f"{i+1:2d}. {p_range[0]:.0f}-{p_range[1]:.0f}hPa, RH{rh_range[0]:.0f}-{rh_range[1]:.0f}%: "
          f"{count:3d} cases, Tmin={tmin:.1f}°C, Tmax={tmax:.1f}°C")