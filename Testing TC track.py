#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 10:13:20 2026

@author: shanwong
"""

import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib.patches as mpatches
from datetime import datetime

# Load the data to python
path = '/Users/shanwong/Desktop/Python Mini Project/TC tracks/'
data = np.genfromtxt(path + 'TS Penha.csv', skip_header=1, delimiter=',', dtype=str)

# Extract the whole column to obtain the data
Date = data[:, 0]  # All rows, 1st column
Latitude = data[:, 1].astype(float)   # All rows, 2nd column
Longitude = data[:, 2].astype(float)   # All rows, 3rd column
Intensity = data[:, 3].astype(float)  # All rows, 4th column

# Create figure
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())

# Set extent and add coastlines
ax.set_extent([100, 140, 5, 40], crs=ccrs.PlateCarree())  # Western North Pacific
# ax.set_extent([105, 125, 10, 30], crs=ccrs.PlateCarree())  # South China Sea
# ax.set_extent([106, 123, 15, 30], crs=ccrs.PlateCarree())  # 800km
ax.coastlines(linewidth=0.8, resolution='10m')
ax.add_feature(cfeature.BORDERS, linewidth=0.5, linestyle='--', alpha=0.7)
ax.add_feature(cfeature.LAND, facecolor='lightgray', alpha=0.3)
ax.add_feature(cfeature.OCEAN, facecolor='lightblue', alpha=0.3)
ax.add_feature(cfeature.LAKES, facecolor='lightblue', alpha=0.3)
ax.add_feature(cfeature.RIVERS, linewidth=0.5, edgecolor='blue', alpha=0.5)

# Add gridlines with labels
gl = ax.gridlines(draw_labels=True, linewidth=0.5, alpha=0.5, linestyle='--')
gl.top_labels = False
gl.right_labels = False

# Hong Kong coordinates
hk_lon, hk_lat = 114.2, 22.3

# Mark Hong Kong with red X and add label beside it
ax.plot(hk_lon, hk_lat, 'rx', markersize=18, markeredgewidth=2, 
        transform=ccrs.PlateCarree())
# Add Hong Kong label beside the marker
ax.text(hk_lon + 0.2, hk_lat, 'Hong Kong', fontsize=12, color='red',
        fontweight='bold', transform=ccrs.PlateCarree())

# Function to add circles at specific distances (in km)
def add_distance_circle(ax, center_lon, center_lat, distance_km):
    """
    Add a circle of given distance (km) from a center point
    """
    # Convert km to degrees (approximate)
    lat_radius = distance_km / 111.0
    lon_radius = distance_km / (111.0 * np.cos(np.radians(center_lat)))
    
    # Create circle points
    theta = np.linspace(0, 2*np.pi, 200)
    circle_lat = center_lat + lat_radius * np.sin(theta)
    circle_lon = center_lon + lon_radius * np.cos(theta)
    
    # Plot the circle in black
    ax.plot(circle_lon, circle_lat, color='black', linewidth=1,
            linestyle='--', alpha=0.7, transform=ccrs.PlateCarree())

# Add distance circles (all in same black dashed style)
distances = [100, 200, 400, 800]
for dist in distances:
    add_distance_circle(ax, hk_lon, hk_lat, dist)

# Add distance labels (place them to the north of Hong Kong)
for dist in distances:
    lat_radius = dist / 111.0
    lon_radius = dist / (111.0 * np.cos(np.radians(hk_lat)))
    
    # Place text directly north
    text_lat = hk_lat + lat_radius  # Directly north
    text_lon = hk_lon  # Same longitude
    
    ax.text(text_lon, text_lat, f'{dist}km', fontsize=14, color='black',
            ha='center', va='center', transform=ccrs.PlateCarree())

# Define intensity categories and colors
intensity_categories = [
    (0,40, 'gray', 'Low Pressure Area'),        # Low pressure
    (41, 62, 'black', 'Tropical Depression'),      # Tropical Depression
    (63, 87, 'green', 'Tropical Storm'),      # Tropical Storm
    (88, 117, 'blue', 'Severe Tropical Storm'),     # Severe Tropical Storm
    (118, 149, 'red', 'Typhoon'),      # Typhoon
    (150, 184, 'magenta', 'Severe Typhoon'), # Severe Typhoon
    (185, 300, 'purple', 'Super Typhoon')  # Super Typhoon (using 300 as upper limit)
]

# Plot TC track with intensity-based coloring
for i in range(len(Latitude) - 1):
    # Get the intensity at the starting point of the segment
    intensity = Intensity[i]
    
    # Determine color based on intensity
    segment_color = 'gray'  # Default color for intensities below 41 km/h
    
    for min_int, max_int, color, label in intensity_categories:
        if min_int <= intensity <= max_int:
            segment_color = color
            break
    
    # Plot the segment
    ax.plot([Longitude[i], Longitude[i+1]], 
            [Latitude[i], Latitude[i+1]], 
            color=segment_color, linewidth=3,
            transform=ccrs.PlateCarree())
    
    # Add markers at each point
    ax.plot(Longitude[i], Latitude[i], 'o', color=segment_color, 
            markersize=8, transform=ccrs.PlateCarree())

# Add marker for the last point
last_intensity = Intensity[-1]
last_color = 'gray'
for min_int, max_int, color, label in intensity_categories:
    if min_int <= last_intensity <= max_int:
        last_color = color
        break
ax.plot(Longitude[-1], Latitude[-1], 'o', color=last_color, 
        markersize=8, transform=ccrs.PlateCarree())

# Calculate distance and direction from last point to Hong Kong
def haversine_distance(lon1, lat1, lon2, lat2):
    """Calculate distance between two points on Earth using Haversine formula"""
    R = 6371.0  # Earth radius in kilometers
    
    # Convert to radians
    lat1_rad = np.radians(lat1)
    lon1_rad = np.radians(lon1)
    lat2_rad = np.radians(lat2)
    lon2_rad = np.radians(lon2)
    
    # Differences
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    # Haversine formula
    a = np.sin(dlat/2)**2 + np.cos(lat1_rad) * np.cos(lat2_rad) * np.sin(dlon/2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1-a))
    
    return R * c

def calculate_bearing(lon1, lat1, lon2, lat2):
    """Calculate bearing from point 1 to point 2 in degrees"""
    # Convert to radians
    lat1_rad = np.radians(lat1)
    lon1_rad = np.radians(lon1)
    lat2_rad = np.radians(lat2)
    lon2_rad = np.radians(lon2)
    
    # Calculate bearing
    dlon = lon2_rad - lon1_rad
    x = np.sin(dlon) * np.cos(lat2_rad)
    y = np.cos(lat1_rad) * np.sin(lat2_rad) - np.sin(lat1_rad) * np.cos(lat2_rad) * np.cos(dlon)
    
    initial_bearing = np.arctan2(x, y)
    initial_bearing_deg = np.degrees(initial_bearing)
    bearing = (initial_bearing_deg + 360) % 360
    
    return bearing

# Reversed direction in meteorology
def bearing_to_direction(bearing):
    """Convert bearing in degrees to compass direction"""
    directions = ['S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW',
                  'N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE']
    
    idx = round(bearing / 22.5) % 16
    return directions[idx]

# Calculate distance and direction
last_point_distance = haversine_distance(hk_lon, hk_lat, Longitude[-1], Latitude[-1])
bearing = calculate_bearing(Longitude[-1], Latitude[-1], hk_lon, hk_lat)
direction = bearing_to_direction(bearing)

# Get the time from the last data point
last_date_str = Date[-1]  
# Parse the date string
last_date_obj = datetime.strptime(last_date_str, '%d/%m/%Y %H:%M')
formatted_time = last_date_obj.strftime('%Y-%m-%d %H:%M HKT')

# Get the current intensity
last_intensity= Intensity[-1]

# Add distance, direction and time information as text on the map
info_text = f'Issuing time: {formatted_time}\n' \
            f'Current Intensity: {last_intensity:.0f} km/h \n' \
            f'Current Location:{last_point_distance:.0f} km {direction} of HK'
ax.text(0.02, 0.02, info_text, transform=ax.transAxes, fontsize=14,
        verticalalignment='bottom', bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))

# Create custom legend for intensity categories only
legend_patches = []
for min_int, max_int, color, label in intensity_categories:
    if max_int == 300:
        legend_label = f'{label} ({min_int}+ km/h)'
    else:
        legend_label = f'{label} ({min_int}-{max_int} km/h)'
    patch = mpatches.Patch(color=color, label=legend_label)
    legend_patches.append(patch)

# Add the legend (only intensity categories)
ax.legend(handles=legend_patches, fontsize=12, 
          loc='upper left')

# Add the title
plt.title('Track and Intensity of Tropical Storm Penha ', 
          fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()