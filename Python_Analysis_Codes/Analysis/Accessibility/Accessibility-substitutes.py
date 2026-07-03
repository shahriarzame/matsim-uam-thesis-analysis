#!/usr/bin/env python
# coding: utf-8

# In[1]:


# See the headers in Complements code as it is all similar.
# Might opt to merge the Accessbility and Substitutes in one code, as it is practically the same calculation with a different formula with the
# Dissimilarity value


import os
import sys
import pandas as pd
import numpy as np

def process_directory(input_dir):
    # Define the output directory
    output_dir = os.path.join(input_dir, "Accessibility Substitutes")
    
    # Create the output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)


    # Define paths for input and output files
#     output_trip_indicators_path = os.path.join(input_dir, "output_trip_indicators.csv")
#     trips_plz_opportunities_path = r"../../../MATSim-UAM/input/basic/accessibility/optimization_trips_input_accessibility_allTrips.csv"
#     output_path = os.path.join(output_dir, "output_trip_indicators_accessibility.csv")

# # Load the CSV files
#     df_output_trip_indicators = pd.read_csv(output_trip_indicators_path)
#     df_trips_plz_opportunities = pd.read_csv(trips_plz_opportunities_path)

#     # Merge the DataFrames
#     df_merged = pd.merge(df_output_trip_indicators, df_trips_plz_opportunities, left_on="Trip ID", right_on="id", how="left")   
    
#     # Save the updated DataFrame to the appropriate output directory
#     df_merged.to_csv(output_path, index=False)
    
#     print(f"Updated CSV saved to {output_path}")

# Check if the argument for input_dir is provided
if len(sys.argv) < 2:
    print("Usage: python Accessibility-jobs.py <input_dir>")
    sys.exit(1)


input_dir = sys.argv[1]
process_directory(input_dir)


# In[2]:


import os
import pandas as pd
import numpy as np

substitutes_csv_dir = os.path.join(input_dir, "Accessibility Jobs")
output_dir = os.path.join(input_dir, "Accessibility Substitutes")

# Load the output_trip_indicators_accessibility.csv from the "Accessibility Jobs" folder
csv_4_file_path = os.path.join(substitutes_csv_dir, "output_trip_indicators_accessibility.csv")
df = pd.read_csv(csv_4_file_path)

# Fill NaN values with 0 in 'origin_plz' and 'destination_plz'
df['origin_plz'] = df['origin_plz'].fillna(0).astype(int)
df['destination_plz'] = df['destination_plz'].fillna(0).astype(int)

# Load the plz-matrix.csv where Dissimilarity_Value is stored
matrix_path = r'../../../MATSim-UAM/input/basic/accessibility/plz-matrix.csv'
df_matrix = pd.read_csv(matrix_path, index_col=0)

# Ensure the index and columns of the matrix are treated as integers
df_matrix.index = df_matrix.index.astype(int)
df_matrix.columns = df_matrix.columns.astype(int)

# Ensure any empty values are treated as zeros
df_matrix = df_matrix.replace("", np.nan).fillna(0)

# Convert all values to floats (if they are not already)
df_matrix = df_matrix.apply(pd.to_numeric, errors='coerce').fillna(0)


# Filter rows where the purpose is "HBS", "HBE", or "HBR"
df_filtered = df[df['purpose'].isin(['HBS', 'HBE', 'HBR'])].copy()

# Calculate the minimum travel time between car and public transport
df_filtered.loc[:, 'min_travel_time'] = df_filtered[['travel_time_car', 'travel_time_pt']].min(axis=1)

# Map the Dissimilarity_Value from the matrix to each row in df_filtered
def get_dissimilarity_value(row, matrix):
    origin = row['origin_plz']
    destination = row['destination_plz']
    if origin in matrix.index and destination in matrix.columns:
        return matrix.at[origin, destination]
    else:
        return 0

# Apply the Dissimilarity_Value to each row
df_filtered['Dissimilarity_Value'] = df_filtered.apply(get_dissimilarity_value, axis=1, matrix=df_matrix)

# Calculate unit accessibility using the minimum travel time and the Dissimilarity_Value
df_filtered.loc[:, 'unitaccessibility'] = (
    df_filtered["destination_plz_All"] *
    np.exp(-0.1829 * df_filtered['min_travel_time'] / 3600) *
    (df_filtered['Dissimilarity_Value'])
)

# Define the output path to save the result in the same "Accessibility Jobs" folder
#output_path = os.path.join(output_dir, "optimization_trips_input_subs_unit_accessibility_BASE.csv")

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

output_path = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Base.csv")
total_accessibility.to_csv(output_path, index=False)


# In[5]:


import os
import pandas as pd



# Load the Jobs_Zonal_Accessibility_BASE.csv from the "Accessibility Jobs" folder
jobs_accessibility_path = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Base.csv")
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

print(f"Population-weighted average total accessibility Base: {population_weighted_avg_accessibility_Base}")


# In[ ]:





# In[ ]:





# In[6]:


import os
import pandas as pd
import numpy as np

output_dir = os.path.join(input_dir, "Accessibility Substitutes")

# Load the output_trip_indicators_accessibility.csv from the "Accessibility Jobs" folder
csv_4_file_path = os.path.join(substitutes_csv_dir, "output_trip_indicators_accessibility.csv")
df = pd.read_csv(csv_4_file_path)

# Fill NaN values with 0 in 'origin_plz' and 'destination_plz'
df['origin_plz'] = df['origin_plz'].fillna(0).astype(int)
df['destination_plz'] = df['destination_plz'].fillna(0).astype(int)

# Load the plz-matrix.csv where Dissimilarity_Value is stored
matrix_path = r'../../../MATSim-UAM/input/basic/accessibility/plz-matrix.csv'
df_matrix = pd.read_csv(matrix_path, index_col=0)

# Ensure the index and columns of the matrix are treated as integers
df_matrix.index = df_matrix.index.astype(int)
df_matrix.columns = df_matrix.columns.astype(int)

# Ensure any empty values are treated as zeros
df_matrix = df_matrix.replace("", np.nan).fillna(0)

# Convert all values to floats (if they are not already)
df_matrix = df_matrix.apply(pd.to_numeric, errors='coerce').fillna(0)


# Filter rows where the purpose is "HBS", "HBE", or "HBR"
df_filtered = df[df['purpose'].isin(['HBS', 'HBE', 'HBR'])].copy()

# Calculate the UAM travel time
df_filtered['UAM travel time'] = df_filtered['Access Travel Time'] + df_filtered['Egress Travel Time'] + df_filtered['Flight Time']

# Calculate the minimum travel time between car and public transport
df_filtered.loc[:, 'min_travel_time'] = df_filtered[['travel_time_car', 'travel_time_pt', 'UAM travel time']].min(axis=1)

# Map the Dissimilarity_Value from the matrix to each row in df_filtered
def get_dissimilarity_value(row, matrix):
    origin = row['origin_plz']
    destination = row['destination_plz']
    if origin in matrix.index and destination in matrix.columns:
        return matrix.at[origin, destination]
    else:
        return 0

# Apply the Dissimilarity_Value to each row
df_filtered['Dissimilarity_Value'] = df_filtered.apply(get_dissimilarity_value, axis=1, matrix=df_matrix)

# Calculate unit accessibility using the minimum travel time and the Dissimilarity_Value
df_filtered.loc[:, 'unitaccessibility'] = (
    df_filtered["destination_plz_All"] *
    np.exp(-0.1829 * df_filtered['min_travel_time'] / 3600) *
    (df_filtered['Dissimilarity_Value'])
)

# Define the output path to save the result in the same "Accessibility Jobs" folder
#output_path = os.path.join(output_dir, "substitutes_unit_accessibility_Current.csv")

# Save the updated DataFrame to a new CSV file
#df_filtered.to_csv(output_path, index=False)

#print(f"Updated CSV saved to {output_path}")

# Optionally, display the first few rows of the resulting DataFrame
df_filtered.head()


# In[7]:


# Remove rows where origin_zone and destination_zone are the same
df = df_filtered[df_filtered["origin_plz"] != df_filtered["destination_plz"]]

# Calculate the average unit accessibility for each origin-destination pair
accessibility = df.groupby(["origin_plz", "destination_plz"])[["unitaccessibility"]].mean().reset_index()

# Save the result to a new CSV file
#output_csv = r"../../MATSim-UAM/input/scenarios/Beta-test=0.01,0.001-100,70,50cl/0.1-70/optimization_trips_input_jobs_average_unit_accessibility_intraZonal_BASE.csv"  # Replace with the desired path for your output CSV file
#accessibility.to_csv(output_csv, index=False)


# In[8]:


# 计算每个zone的caraccessibility和OBUAMaccessibility
total_accessibility = accessibility.groupby("origin_plz")["unitaccessibility"].sum().reset_index()
total_accessibility.rename(columns={"unitaccessibility": "total_accessibility"}, inplace=True)

total_accessibility.head()

# Save the result to a new CSV file
# Save the updated DataFrame back to CSV in the "Accessibility Jobs" folder

output_path = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Current.csv")
total_accessibility.to_csv(output_path, index=False)


# In[9]:


import os
import pandas as pd



# Load the Jobs_Zonal_Accessibility_BASE.csv from the "Accessibility Jobs" folder
jobs_accessibility_path = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Current.csv")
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
population_weighted_avg_accessibility_Current = total_weighted_accessibility / total_population

print(f"Population-weighted average total accessibility Current: {population_weighted_avg_accessibility_Current}")


# In[ ]:





# In[ ]:





# In[10]:


import pandas as pd

# Define the file paths
Accessibility_Base_csv_path_1 = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Base.csv")
Accessibility_Current_csv_path_2 = os.path.join(output_dir, "Substitutes_Zonal_Accessibility_Current.csv")

output_file = os.path.join(output_dir, "Substitutes_Accessibility_Improvements.csv")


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

# Calculate the population-weighted average car accessibility
Accessibility_improvement = population_weighted_avg_accessibility_Current - population_weighted_avg_accessibility_Base

print(f"Population-weighted average total accessibility: {population_weighted_avg_accessibility_Current}")
print(f"Total accessibility Improvement: {Accessibility_improvement}")


# In[ ]:





# In[11]:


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
results_output_path = os.path.join(output_dir, "Substitutes_Accessibility_Improvements_Study_Area.csv")

# Save the DataFrame to a CSV file
df_results.to_csv(results_output_path, index=False)

print(f"Results saved to {results_output_path}")

# Optionally, display the results
df_results

