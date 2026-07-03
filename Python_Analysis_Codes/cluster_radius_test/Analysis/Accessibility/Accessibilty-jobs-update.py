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
    output_trip_indicators_accessibility_path = os.path.join(output_dir, "output_trip_indicators_accessibility.csv")
    base_scenario_path = r"/dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/basic/accessibility/Jobs_Zonal_Accessibility_Base.csv"
    population_path = r'../../../MATSim-UAM/input/basic/accessibility/plz-population.csv'

    # Load and merge the initial data
    df_output_trip_indicators = pd.read_csv(output_trip_indicators_path)
    df_trips_plz_opportunities = pd.read_csv(trips_plz_opportunities_path)
    df_merged = pd.merge(df_output_trip_indicators, df_trips_plz_opportunities, left_on="Trip ID", right_on="id", how="left")
    
    # Save the merged data as output_trip_indicators_accessibility.csv
    df_merged.to_csv(output_trip_indicators_accessibility_path, index=False)
    print(f"output_trip_indicators_accessibility.csv saved to {output_trip_indicators_accessibility_path}")

    # Filter and calculate accessibility for current scenario
    df_filtered = df_merged[df_merged['purpose'].isin(['HBW', 'NHBW'])].copy()
    df_filtered['UAM travel time'] = df_filtered['Access Travel Time'] + df_filtered['Egress Travel Time'] + df_filtered['Flight Time']
    df_filtered['min_travel_time'] = df_filtered[['travel_time_car', 'travel_time_pt', 'UAM travel time']].min(axis=1)
    df_filtered['unitaccessibility'] = df_filtered['destination_plz_jobs'] * np.exp(-0.2 * df_filtered['min_travel_time'] / 3600)

    # Calculate total accessibility for each zone
    accessibility = df_filtered[df_filtered["origin_plz"] != df_filtered["destination_plz"]].groupby(["origin_plz", "destination_plz"])["unitaccessibility"].mean().reset_index()
    total_accessibility = accessibility.groupby("origin_plz")["unitaccessibility"].sum().reset_index()
    total_accessibility.rename(columns={"unitaccessibility": "total_accessibility"}, inplace=True)

    # Save Jobs_Zonal_Accessibility_Current.csv
    current_scenario_path = os.path.join(output_dir, "Jobs_Zonal_Accessibility_Current.csv")
    total_accessibility.to_csv(current_scenario_path, index=False)

    # Load base scenario and calculate improvements
    df_base_scenario = pd.read_csv(base_scenario_path)
    merged_df = pd.merge(df_base_scenario, total_accessibility, on='origin_plz', suffixes=('_base', '_current'))
    merged_df['Improved Accessibility'] = merged_df['total_accessibility_current'] - merged_df['total_accessibility_base']

    # Save Jobs_Accessibility_Improvements.csv
    improvements_path = os.path.join(output_dir, "Jobs_Accessibility_Improvements.csv")
    merged_df[['origin_plz', 'Improved Accessibility']].to_csv(improvements_path, index=False)

    # Calculate population-weighted accessibility
    df_population = pd.read_csv(population_path)
    df_population['plz'] = df_population['plz'].astype(float)
    merged_df['origin_plz'] = merged_df['origin_plz'].astype(float)

    df_merged_with_pop = pd.merge(merged_df, df_population, left_on='origin_plz', right_on='plz', how='inner')
    df_merged_with_pop['weighted_accessibility_current'] = df_merged_with_pop['total_accessibility_current'] * df_merged_with_pop['Population']
    df_merged_with_pop['weighted_accessibility_base'] = df_merged_with_pop['total_accessibility_base'] * df_merged_with_pop['Population']

    total_population = df_merged_with_pop['Population'].sum()
    population_weighted_avg_accessibility_Current = df_merged_with_pop['weighted_accessibility_current'].sum() / total_population
    population_weighted_avg_accessibility_Base = df_merged_with_pop['weighted_accessibility_base'].sum() / total_population

    Accessibility_improvement = population_weighted_avg_accessibility_Current - population_weighted_avg_accessibility_Base
    Accessibility_improvement_percentage = (Accessibility_improvement / population_weighted_avg_accessibility_Base) * 100

    # Save Jobs_Accessibility_Improvements_Study_Area.csv
    results = {
        'Population-weighted average accessibility of Study Area (Base)': [population_weighted_avg_accessibility_Base],
        'Population-weighted average accessibility of Study Area (Current)': [population_weighted_avg_accessibility_Current],
        'Accessibility Improvement of Study Area': [Accessibility_improvement],
        'Accessibility Improvement (%) of Study Area': [Accessibility_improvement_percentage]
    }
    df_results = pd.DataFrame(results)
    results_output_path = os.path.join(output_dir, "Jobs_Accessibility_Improvements_Study_Area.csv")
    df_results.to_csv(results_output_path, index=False)

    print(f"All required files have been generated in the {output_dir} directory.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python Accessibility-jobs-optimized.py <input_dir>")
        sys.exit(1)

    input_dir = sys.argv[1]
    process_directory(input_dir)