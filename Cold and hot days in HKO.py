#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Feb  5 21:52:53 2025

@author: shanwong
"""

# Import the python libaries
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
import scipy.stats as stats

# Load the data to python
path='/Users/shanwong/Desktop/Python Mini Project/Estimating Tmin/'
data = np.genfromtxt(path+'Relation of HKO minimum temperature and air pressure.csv',skip_header=1, delimiter=',') 

# Extract the whole column to obtain the data
Date = data[:, 0] # All rows, 1st column
Pressure = data[:, 1] # All rows, 2nd column
Tmax= data[:, 2] # All rows, 3rd column
Tmin= data[:, 4] # All rows, 5th column
Month= data [:, 9] # All rows, 10th column

# Compute the normal distribution parameter for minimum temperature
x=np.arange(0,40,1)
norm1= stats.norm.pdf(x,np.mean(Tmin), np.std(Tmin))

# Plot of normal distribution for minimum temperature
fig, ax = plt.subplots()
plt.hist(Tmin, x ,color='blue',density=True)   # Density histogram to show the normal distribution curve
plt.plot(x,norm1)

# Tidy the figure 
ax.set_xlabel('Minimum Temperature [°C]')
ax.set_ylabel('Probability')
ax.set_title('Plot of normal distribution with HKO Minimum Temperature')
ax.legend(["Normal Distribution Fit", "Frequency"])
plt.show()

# Compute the normal distribution parameter for maximum temperature
y=np.arange(5,45,1)
norm2= stats.norm.pdf(y,np.mean(Tmax), np.std(Tmax))

# Plot of normal distribution
fig2, ax2 = plt.subplots()
plt.hist(Tmax, y ,color='red',density=True)   # Density histogram to show the normal distribution curve
plt.plot(y,norm2)

# Tidy the figure 
ax2.set_xlabel('Maximum Temperature [°C]')
ax2.set_ylabel('Probability')
ax2.set_title('Plot of normal distribution with HKO Maxmum Temperature')
ax2.legend(["Normal Distribution Fit", "Frequency"])
plt.show()

# Define very cold, cold, hot, very hot and hot night by HKO definition
def Very_Cold(Tmin):
 return(Tmin <= 7.0)
def Cold(Tmin):
 return(Tmin <= 12.0)
def Very_Hot(Tmax): 
 return(Tmax >= 33.0)
def Extremely_Hot(Tmax):
 return(Tmax >= 35.0) 
def Hot_Night(Tmin):
 return(Tmin >= 28.0)    
     
# Calculate the probability of very cold, cold, hot, very hot and hot night
P_V_Cold= np.mean(Very_Cold(Tmin))
P_Cold= np.mean(Cold(Tmin))
P_V_Hot= np.mean(Very_Hot(Tmax))
P_E_Hot= np.mean(Extremely_Hot(Tmax))
P_Hot_Night= np.mean(Hot_Night(Tmin))

# Calculate return period of very cold, cold, hot, very hot and hot night
Return_V_Cold= 1/P_V_Cold
Return_Cold= 1/P_Cold
Return_V_Hot= 1/P_V_Hot
Return_E_Hot= 1/P_E_Hot
Return_Hot_Night= 1/P_Hot_Night

# Print the results
print(f'Correspondingly, the probability and return period of very cold night (Min Temp <=7.0°C) is: {P_V_Cold:.4f}, {Return_V_Cold:.2f}')
print(f'Correspondingly, the probability and return period of cold night (Min Temp <=12.0°C) is: {P_Cold:.4f}, {Return_Cold:.2f}')
print(f'Correspondingly, the probability and return period of hot days (Max Temp >=33.0°C) is: {P_V_Hot:.4f}, {Return_V_Hot:.2f}')
print(f'Correspondingly, the probability and return period of very hot days (Max Temp >=35.0°C) is: {P_E_Hot:.4f}, {Return_E_Hot:.2f}')
print(f'Correspondingly, the probability and return period of hot night (Min Temp >=28.0°C) is: {P_Hot_Night:.4f}, {Return_Hot_Night:.2f}\n')

def Ext_Win(Month):
 return((Month <= 3) | (Month >= 10))  

# Calculate the probability of very cold and cold days in extended winter
P_V_Cold_Win= np.sum((Ext_Win(Month)) & (Very_Cold(Tmin)))/ np.sum(Ext_Win(Month))
P_Cold_Win= np.sum((Ext_Win(Month)) & (Cold(Tmin)))/ np.sum(Ext_Win(Month))
Return_V_Cold_Win= 1/P_V_Cold_Win
Return_Cold_Win= 1/P_Cold_Win

# Print the results
print(f'Correspondingly, the probability and return period of very cold night in extended winter (Min Temp <=7.0°C) is: {P_V_Cold_Win:.4f}, {Return_V_Cold_Win:.2f}')
print(f'Correspondingly, the probability and return period of cold night in extended winter (Min Temp <=12.0°C) is: {P_Cold_Win:.4f}, {Return_Cold_Win:.2f}\n')

# Create the dataset for cold days every month every year
cold_days=[
np.sum((Month==1)& (Cold(Tmin)))/25,   #Jan
np.sum((Month==2)& (Cold(Tmin)))/25,   #Feb
np.sum((Month==3)& (Cold(Tmin)))/25,   #Mar
np.sum((Month==4)& (Cold(Tmin)))/25,   #Apr
np.sum((Month==5)& (Cold(Tmin)))/25,   #May
np.sum((Month==6)& (Cold(Tmin)))/25,   #Jun
np.sum((Month==7)& (Cold(Tmin)))/25,   #Jul
np.sum((Month==8)& (Cold(Tmin)))/25,   #Aug
np.sum((Month==9)& (Cold(Tmin)))/25,   #Sep
np.sum((Month==10)& (Cold(Tmin)))/25,   #Oct
np.sum((Month==11)& (Cold(Tmin)))/25,   #Nov
np.sum((Month==12)& (Cold(Tmin)))/25]   #Dec

# Create the dataset for very cold days every month every year
V_cold_days=[
np.sum((Month==1)& (Very_Cold(Tmin)))/25,   #Jan
np.sum((Month==2)& (Very_Cold(Tmin)))/25,   #Feb
np.sum((Month==3)& (Very_Cold(Tmin)))/25,   #Mar
np.sum((Month==4)& (Very_Cold(Tmin)))/25,   #Apr
np.sum((Month==5)& (Very_Cold(Tmin)))/25,   #May
np.sum((Month==6)& (Very_Cold(Tmin)))/25,   #Jun
np.sum((Month==7)& (Very_Cold(Tmin)))/25,   #Jul
np.sum((Month==8)& (Very_Cold(Tmin)))/25,   #Aug
np.sum((Month==9)& (Very_Cold(Tmin)))/25,   #Sep
np.sum((Month==10)& (Very_Cold(Tmin)))/25,   #Oct
np.sum((Month==11)& (Very_Cold(Tmin)))/25,   #Nov
np.sum((Month==12)& (Very_Cold(Tmin)))/25]   #Dec

# Create every month in x-axis 
months= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
x = np.arange(len(months))  # Divide x-axis into equal 12 months

# Plot of number of cold days against month
width = 0.40  # Width of each bar
fig3, ax3 = plt.subplots()
plt.bar(x-width/2, cold_days, width, color='blue')    #Cold days on the left
plt.bar(x+width/2, V_cold_days, width, color='darkblue')    #Very cold days on the right

# Tidy the figure 
ax3.set_xlabel('Months')
ax3.set_ylabel('Number of days')
ax3.set_title('Averaged numbers of Cold and Very Cold Night recorded by HKO from 2000 to 2024')
ax3.set_xticks(x)   #Shift x-axis to start from Jan
ax3.set_xticklabels(months)   #Shift x-axis label (months) to start from Jan
ax3.legend(["Cold days", "Very Cold days"])
plt.show()

# Create the dataset for Very hot days every month every year
V_hot_days=[
np.sum((Month==1)& (Very_Hot(Tmax)))/25,   #Jan
np.sum((Month==2)& (Very_Hot(Tmax)))/25,   #Feb
np.sum((Month==3)& (Very_Hot(Tmax)))/25,   #Mar
np.sum((Month==4)& (Very_Hot(Tmax)))/25,   #Apr
np.sum((Month==5)& (Very_Hot(Tmax)))/25,   #May
np.sum((Month==6)& (Very_Hot(Tmax)))/25,   #Jun
np.sum((Month==7)& (Very_Hot(Tmax)))/25,   #Jul
np.sum((Month==8)& (Very_Hot(Tmax)))/25,   #Aug
np.sum((Month==9)& (Very_Hot(Tmax)))/25,   #Sep
np.sum((Month==10)& (Very_Hot(Tmax)))/25,   #Oct
np.sum((Month==11)& (Very_Hot(Tmax)))/25,   #Nov
np.sum((Month==12)& (Very_Hot(Tmax)))/25]   #Dec    

# Create the datset for Extremely hot days every month every year
E_hot_days=[
np.sum((Month==1)& (Extremely_Hot(Tmax)))/25,   #Jan
np.sum((Month==2)& (Extremely_Hot(Tmax)))/25,   #Feb
np.sum((Month==3)& (Extremely_Hot(Tmax)))/25,   #Mar
np.sum((Month==4)& (Extremely_Hot(Tmax)))/25,   #Apr
np.sum((Month==5)& (Extremely_Hot(Tmax)))/25,   #May
np.sum((Month==6)& (Extremely_Hot(Tmax)))/25,   #Jun
np.sum((Month==7)& (Extremely_Hot(Tmax)))/25,   #Jul
np.sum((Month==8)& (Extremely_Hot(Tmax)))/25,   #Aug
np.sum((Month==9)& (Extremely_Hot(Tmax)))/25,   #Sep
np.sum((Month==10)& (Extremely_Hot(Tmax)))/25,   #Oct
np.sum((Month==11)& (Extremely_Hot(Tmax)))/25,   #Nov
np.sum((Month==12)& (Extremely_Hot(Tmax)))/25]   #Dec   

# Create the dataset for hot nights every month every year
Hot_Nights=[
np.sum((Month==1)& (Hot_Night(Tmin)))/25,   #Jan
np.sum((Month==2)& (Hot_Night(Tmin)))/25,   #Feb
np.sum((Month==3)& (Hot_Night(Tmin)))/25,   #Mar
np.sum((Month==4)& (Hot_Night(Tmin)))/25,   #Apr
np.sum((Month==5)& (Hot_Night(Tmin)))/25,   #May
np.sum((Month==6)& (Hot_Night(Tmin)))/25,   #Jun
np.sum((Month==7)& (Hot_Night(Tmin)))/25,   #Jul
np.sum((Month==8)& (Hot_Night(Tmin)))/25,   #Aug
np.sum((Month==9)& (Hot_Night(Tmin)))/25,   #Sep
np.sum((Month==10)& (Hot_Night(Tmin)))/25,   #Oct
np.sum((Month==11)& (Hot_Night(Tmin)))/25,   #Nov
np.sum((Month==12)& (Hot_Night(Tmin)))/25]   #Dec 

# Plot of number of hot days against month
width = 0.30  # Width of each bar
fig4, ax4 = plt.subplots()
plt.bar(x-width, V_hot_days,width, color='red')  
plt.bar(x, E_hot_days,width, color='darkred')  
plt.bar(x+width, Hot_Nights,width, color='darkorange')

# Tidy the figure 
ax4.set_xlabel('Months')
ax4.set_ylabel('Number of days')
ax4.set_title('Averaged numbers of Very Hot, Extremely Hot Days and hot nights recorded by HKO from 2000 to 2024')
ax4.set_xticks(x)   #Shift x-axis to start from Jan
ax4.set_xticklabels(months)   #Shift x-axis label (months) to start from Jan
ax4.legend(["Very Hot days", "Extremely Hot days", "Hot Nights"])
plt.show()

print(f'The units of all return periods are days')




