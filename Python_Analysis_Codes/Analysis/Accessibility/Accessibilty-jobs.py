#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# # Setting up the directory for input from the runner. This code has to be run by the runner. Stand-alone code is in the old folder. 
# # Maybe this could be stand alone if directory is input manually directly

import os
import sys
import pandas as pd
import numpy as np

def process_directory(input_dir):
    # Define the output directory
    output_dir = os.path.join(input_dir, "Accessibility Jobs")
    
    # Create the output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Define paths for input and output files
    output_trip_indicators_path = os.path.join(input_dir, "output_trip_indicators.csv")
    trips_plz_opportunities_path = r"../../../MATSim-UAM/input/basic/accessibility/optimization_trips_input_accessibility_allTrips.csv"
    output_path = os.path.join(output_dir, "output_trip_indicators_accessibility.csv")

    # Load the CSV files
    df_output_trip_indicators = pd.read_csv(output_trip_indicators_path)
    df_trips_plz_opportunities = pd.read_csv(trips_plz_opportunities_path)

    # Merge the DataFrames
    df_merged = pd.merge(df_output_trip_indicators, df_trips_plz_opportunities, left_on="Trip ID", right_on="id", how="left")   
    
    # Save the updated DataFrame to the appropriate output directory
    df_merged.to_csv(output_path, index=False)
    
    print(f"Updated CSV saved to {output_path}")

# Check if the argument for input_dir is provided
if len(sys.argv) < 2:
    print("Usage: python Accessibility-jobs.py <input_dir>")
    sys.exit(1)

input_dir = sys.argv[1]
process_directory(input_dir)


# In[1]:


# BASE CASE Calculation
# It is not sensible to do this calculation for all scenarios everytime. But we keep it for now

# This is for jobs. Only Work ttrips are taken. 
# Logic is: For the fastest trip calculate the accessibility.

output_dir = os.path.join(input_dir, "Accessibility Jobs")

# Define the path to the CSV file in the "Accessibility Jobs" folder
csv_4_file_path = os.path.join(output_dir, "output_trip_indicators_accessibility.csv")

# Load the CSV file into a DataFrame
df = pd.read_csv(csv_4_file_path)

# Filter rows where the purpose is "HBW" or "NHBW"
df_filtered = df[df['purpose'].isin(['HBW', 'NHBW'])].copy()

# Calculate the minimum travel time between car and public transport
df_filtered.loc[:, 'min_travel_time'] = df_filtered[['travel_time_car', 'travel_time_pt']].min(axis=1)

# Calculate unit accessibility using the minimum travel time
df_filtered.loc[:, 'unitaccessibility'] = df_filtered["destination_plz_jobs"] * np.exp(-0.2 * df_filtered['min_travel_time']/3600)

# Define the output path to save the result in the same "Accessibility Jobs" folder
#output_path = os.path.join(output_dir, "optimization_trips_input_jobs_unit_accessibility_BASE.csv")

# Save the updated DataFrame to a new CSV file
#df_filtered.to_csv(output_path, index=False)

#print(f"Updated CSV saved to {output_path}")

# Optionally, display the first few rows of the resulting DataFrame
df_filtered.head()


# In[3]:


# Remove rows where origin_zone and destination_zone are the same
df = df_filtered[df_filtered["origin_plz"] != df_filtered["destination_plz"]]

# Calculate the average unit accessibility for each origin-destination pair
accessibility = df.groupby(["origin_plz", "destination_plz"])[["unitaccessibility"]].mean().reset_index()

# Save the result to a new CSV file
#output_csv = r"../../MATSim-UAM/input/scenarios/Beta-test=0.01,0.001-100,70,50cl/0.1-70/optimization_trips_input_jobs_average_unit_accessibility_intraZonal_BASE.csv"  # Replace with the desired path for your output CSV file
#accessibility.to_csv(output_csv, index=False)


# In[4]:


# 计算每个zone的caraccessibility和OBUAMaccessibility
total_accessibility = accessibility.groupby("origin_plz")["unitaccessibility"].sum().reset_index()
total_accessibility.rename(columns={"unitaccessibility": "total_accessibility"}, inplace=True)

total_accessibility.head()

# Save the result to a new CSV file
# Save the updated DataFrame back to CSV in the "Accessibility Jobs" folder

output_path = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Base.csv")
total_accessibility.to_csv(output_path, index=False)


# In[5]:


import os
import pandas as pd

# Define the base directory path where the "Accessibility Jobs" folder is located

output_dir = os.path.join(input_dir, "Accessibility Jobs")

# Load the Jobs_Zonal_Accessibility_BASE.csv from the "Accessibility Jobs" folder
jobs_accessibility_path = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Base.csv")
df_accessibility = pd.read_csv(jobs_accessibility_path)

# Load the population data
population_data_path = r'../../../MATSim-UAM/input/basic/accessibility/plz-population.csv'
df_population = pd.read_csv(population_data_path)

# Convert 'origin_plz' and 'plz' to float (double)
df_accessibility['origin_plz'] = df_accessibility['origin_plz'].astype(float)
df_population['plz'] = df_population['plz'].astype(float)

# Merge the data on PLZ
df_merged = pd.merge(df_accessibility, df_population, left_on='origin_plz', right_on='plz', how='inner')

# Convert 'total_accessibility' and 'Population' to float
df_merged['total_accessibility'] = df_merged['total_accessibility'].astype(float)
df_merged['Population'] = df_merged['Population'].astype(float)

# Calculate the weighted accessibility
df_merged['weighted_accessibility'] = df_merged['total_accessibility'] * df_merged['Population']

# Sum of weighted accessibilities and total population
total_weighted_accessibility = df_merged['weighted_accessibility'].sum()
total_population = df_merged['Population'].sum()

# Calculate the population-weighted average car accessibility
population_weighted_avg_accessibility_Base = total_weighted_accessibility / total_population

print(f"Population-weighted average total accessibility: {population_weighted_avg_accessibility_Base}")


# In[ ]:





# In[ ]:





# In[6]:


# Current Case Calculation
# This is for jobs. Only Work ttrips are taken. 
# Logic is: For the fastest trip calculate the accessibility.

import pandas as pd
import numpy as np

jobs_accessibility_path = os.path.join(output_dir, "output_trip_indicators_accessibility.csv")

df = pd.read_csv(jobs_accessibility_path)

# Filter the DataFrame for the specific purposes
df_filtered = df[df['purpose'].isin(['HBW', 'NHBW'])].copy()

# Replace NaN values with 0 in the relevant columns
#df_filtered[['Access Travel Time', 'Egress Travel Time', 'Flight Time']] = df_filtered[['Access Travel Time', 'Egress Travel Time', 'Flight Time']].fillna(0)

# Calculate the UAM travel time
df_filtered['UAM travel time'] = df_filtered['Access Travel Time'] + df_filtered['Egress Travel Time'] + df_filtered['Flight Time']

# Calculate the minimum travel time between car, public transport, and UAM
df_filtered['min_travel_time'] = df_filtered[['travel_time_car', 'travel_time_pt', 'UAM travel time']].min(axis=1)

# Calculate unit accessibility
df_filtered['unitaccessibility'] = df_filtered['destination_plz_jobs'] * np.exp(-0.2 * df_filtered['min_travel_time'] / 3600)

# Display the first few rows of the resulting DataFrame to verify
print(df_filtered[['destination_plz_jobs', 'min_travel_time', 'unitaccessibility']].head())

# Define the output path
#output_path = r"../../MATSim-UAM/input/scenarios/Beta-test=0.01,0.001-100,70,50cl/0.1-70/optimization_trips_input_jobs_unit_accessibility.csv"

# Save the updated DataFrame to a new CSV file
#df_filtered.to_csv(output_path, index=False)

#print(f"Updated CSV saved to {output_path}")


# In[7]:


# Remove rows where origin_zone and destination_zone are the same
df = df_filtered[df_filtered["origin_plz"] != df_filtered["destination_plz"]]

# Calculate the average unit accessibility for each origin-destination pair
accessibility = df.groupby(["origin_plz", "destination_plz"])[["unitaccessibility"]].mean().reset_index()

# Save the result to a new CSV file
#output_csv = r"../../MATSim-UAM/input/scenarios/Beta-test=0.01,0.001-100,70,50cl/0.1-70/optimization_trips_input_jobs_unit_accessibility_2.csv"  # Replace with the desired path for your output CSV file
#accessibility.to_csv(output_csv, index=False)


# In[8]:


# 计算每个zone的caraccessibility和OBUAMaccessibility
total_accessibility = accessibility.groupby("origin_plz")["unitaccessibility"].sum().reset_index()
total_accessibility.rename(columns={"unitaccessibility": "total_accessibility"}, inplace=True)

total_accessibility.head()

# Save the result to a new CSV file
csv_path = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Current.csv")
total_accessibility.to_csv(csv_path, index=False)


# In[9]:


# Calculates the zonal accessibility improvements and savees it as csv

import pandas as pd

# Define the file paths
Accessibility_Base_csv_path_1 = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Base.csv")
Accessibility_Current_csv_path_2 = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Current.csv")

output_file = os.path.join(output_dir, "Jobs_Accessibility_Improvements.csv")


# Load both CSV files
df1 = pd.read_csv(Accessibility_Base_csv_path_1)
df2 = pd.read_csv(Accessibility_Current_csv_path_2)

# Merge the DataFrames on 'origin_plz'
merged_df = pd.merge(df1, df2, on='origin_plz', suffixes=('_file1', '_file2'))

# Subtract the total_accessibility of the 2nd file from the 1st file
merged_df['Improved Accessibility'] = merged_df['total_accessibility_file2'] - merged_df['total_accessibility_file1']

# Select relevant columns for output
output_df = merged_df[['origin_plz', 'Improved Accessibility']]

# Save the resulting DataFrame to a new CSV file

output_df.to_csv(output_file, index=False)

print(f"Accessibility Improvements have been calculated and saved to: {output_file}")


# In[10]:


# Calculate the total population weighted accessibility of the entire study area. 

import pandas as pd

# Load the data
jobs_accessibility_current_path = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Current.csv")
df_accessibility = pd.read_csv(jobs_accessibility_current_path)
df_population = pd.read_csv('../../../MATSim-UAM/input/basic/accessibility/plz-population.csv')

# Convert 'origin_plz' and 'plz' to float (double)
df_accessibility['origin_plz'] = df_accessibility['origin_plz'].astype(float)
df_population['plz'] = df_population['plz'].astype(float)

# Merge the data on PLZ
df_merged = pd.merge(df_accessibility, df_population, left_on='origin_plz', right_on='plz', how='inner')

# Convert 'total_accessibility' and 'Population' to float
df_merged['total_accessibility'] = df_merged['total_accessibility'].astype(float)
df_merged['Population'] = df_merged['Population'].astype(float)

# Calculate the weighted accessibility
df_merged['weighted_accessibility'] = df_merged['total_accessibility'] * df_merged['Population']

# Sum of weighted accessibilities and total population
total_weighted_accessibility = df_merged['weighted_accessibility'].sum()
total_population = df_merged['Population'].sum()

# Calculate the population-weighted average car accessibility
population_weighted_avg_accessibility_Current = total_weighted_accessibility / total_population
Accessibility_improvement = population_weighted_avg_accessibility_Current - population_weighted_avg_accessibility_Base

print(f"Population-weighted average total accessibility: {population_weighted_avg_accessibility_Current}")
print(f"Total accessibility Improvement: {Accessibility_improvement}")


# In[ ]:


# Saves the result as a csv. 

import pandas as pd
import os

# Assuming population_weighted_avg_accessibility_Base and population_weighted_avg_accessibility_Current are already calculated

# Calculate Accessibility Improvement as a percentage
Accessibility_improvement_percentage = (Accessibility_improvement / population_weighted_avg_accessibility_Base) * 100
print(f"Total accessibility Improvement (%): {Accessibility_improvement_percentage}")
# Save the results to a CSV file
results = {
    'Population-weighted average accessibility of Study Area (Base)': [population_weighted_avg_accessibility_Base],
    'Population-weighted average accessibility of Study Area (Current)': [population_weighted_avg_accessibility_Current],
    'Accessibility Improvement of Study Area': [Accessibility_improvement],
    'Accessibility Improvement (%) of Study Area': [Accessibility_improvement_percentage]
}

# Convert the dictionary to a DataFrame
df_results = pd.DataFrame(results)

# Define the output path for the results CSV file
results_output_path = os.path.join(output_dir, "Jobs_Accessibility_Improvements_Study_Area.csv")

# Save the DataFrame to a CSV file
df_results.to_csv(results_output_path, index=False)

print(f"Results saved to {results_output_path}")

# Optionally, display the results
df_results


# In[ ]:





# In[ ]:




