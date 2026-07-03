1. Run Accessibility Analysis and ms_lu_netwAc_Econ Analysis concurrently
2. (OPTIONAL) Run Cluster Radius Test
3. Run scenario_results_collector
4. Run scenario_results_refiner
5. Donwload Scenario_Analysis_Results_Refined.csv

6. Download all the Scenario_Analysis_Results_Refined.csv's and go to the local Python code at JThesis_Python_Local_Codes/STOCHASTICITY_ANALYSIS/Stochasticity_mean_cv_std.ipynb
and use it to find the mean results.

7. From the final csv find the Construction Cost per Stage (Insert a new column) by subtracting the cummulative cost of the previous Stage from the next stage.
6. Find the Calculated Objective function (Insert a new column) by adding the "Saved Generalized Cost (euros)" and "Saved Emission Cost (euros)" and substracting the "Total Vertiport Construction Cost per STAGE". 

8. (Usually) Keep the columns: Objective Function Score (Thousand Units)	Total Saved Generalized Cost (Thousand Euro)	Total Saved Emission (Tonne)	Total Saved Travel Time (Thousand hours)	UAM Mode Share (%)	Total Vertiport Construction Cost (Thousand Euro per day)	Total Vertiport Capacity (Thousand Pax)	Average Maximum Saturation Rate (%)	UAM Flight Distance to Access & Egress Distance Ratio	Jobs Accessibility Improvement (%)	Population (%) Coverage of Vertiport Network	Net Profit per day (Thousand Euro)

9. (Usually) Rename the columns to: Optimization Score	Saved Generalized Cost	Saved Emission	Saved Travel Time	UAM Mode Share 	Cumulative Construction Cost	Vertiport Capacity	Average Maximum Saturation Rate 	Flight to Access Egress Ratio	Jobs Accessibility Increase	Population Coverage 	Net Profit


