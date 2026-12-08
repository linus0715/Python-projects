#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 10:04:14 2026

@author: shanwong
"""

import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

# Create figure and axes with PlateCarree projection
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(1, 1, 1, projection=ccrs.PlateCarree())

# Set extent and add coastlines
#ax.set_extent([-80, 30, 5, 75], crs=ccrs.PlateCarree())   # North Atlantic, from 80W to 30E and 5N to 75N
#ax.set_extent([105, 125, 10, 30], crs=ccrs.PlateCarree())  # South China Sea
ax.set_extent([113.8, 114.5, 22.1, 22.6], crs=ccrs.PlateCarree())  # Hong Kong
#ax.set_extent([100, 140, 5, 40], crs=ccrs.PlateCarree()) # Western North Pacific

# Add various map features
ax.add_feature(cfeature.COASTLINE, linewidth=0.8)
ax.add_feature(cfeature.BORDERS, linewidth=0.5, linestyle='--', alpha=0.7)
ax.add_feature(cfeature.LAND, facecolor='lightgray', alpha=0.3)
ax.add_feature(cfeature.OCEAN, facecolor='lightblue', alpha=0.3)
ax.add_feature(cfeature.LAKES, facecolor='lightblue', alpha=0.3)
ax.add_feature(cfeature.RIVERS, linewidth=0.5, edgecolor='blue', alpha=0.5)

# Add gridlines
gl = ax.gridlines(draw_labels=True, linewidth=0.5, color='gray', alpha=0.5, linestyle='--')
gl.top_labels = False
gl.right_labels = False
gl.xlabel_style = {'size': 10}
gl.ylabel_style = {'size': 10}

# Add title
ax.set_title('Map of Hong Kong', fontsize=14, pad=20)

plt.tight_layout()
plt.show()