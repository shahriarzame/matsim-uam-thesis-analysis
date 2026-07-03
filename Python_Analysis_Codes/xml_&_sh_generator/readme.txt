Step 1. Create the combined_parameters.csv. Most crucial part. Don't make errors in the parameter tags or values. Very careful here.
Format:
ParentFolder,Folder,Parameter,Value
-1000,500,num_of_selected_vertiports,500
-1000,500,beta_constructionCost,-1000
-1000,400,num_of_selected_vertiports,400
-1000,400,beta_constructionCost,-1000
-1000,300,num_of_selected_vertiports,300
-1000,300,beta_constructionCost,-1000
-1000,200,num_of_selected_vertiports,200
-1000,200,beta_constructionCost,-1000
-1000,100,num_of_selected_vertiports,100
-1000,100,beta_constructionCost,-1000
-1000,600,num_of_selected_vertiports,600
-1000,600,beta_constructionCost,-1000
-10000,500,num_of_selected_vertiports,500
-10000,500,beta_constructionCost,-10000
-10000,400,num_of_selected_vertiports,400
-10000,400,beta_constructionCost,-10000
-10000,300,num_of_selected_vertiports,300
-10000,300,beta_constructionCost,-10000
-10000,200,num_of_selected_vertiports,200
-10000,200,beta_constructionCost,-10000
-10000,100,num_of_selected_vertiports,100
-10000,100,beta_constructionCost,-10000
-10000,600,num_of_selected_vertiports,600
-10000,600,beta_constructionCost,-10000
-0.1,500,num_of_selected_vertiports,500
-0.1,500,beta_constructionCost,-0.1
-0.1,400,num_of_selected_vertiports,400
-0.1,400,beta_constructionCost,-0.1
-0.1,300,num_of_selected_vertiports,300
-0.1,300,beta_constructionCost,-0.1
-0.1,200,num_of_selected_vertiports,200
-0.1,200,beta_constructionCost,-0.1
-0.1,100,num_of_selected_vertiports,100
-0.1,100,beta_constructionCost,-0.1
-0.1,600,num_of_selected_vertiports,600
-0.1,600,beta_constructionCost,-0.1


ParentFolder or Folder can be omitted to have one folder for each run.



Step 2. Use the XML generator to generate the folders, subfolders, parameters-for-xml.csvs, scenario_configuration.xmls. Need to have a base scenario_configuration.xml to make changes to it by the parameters-for-xml.csvs.

Step 3. Use the sh-generator to generate the .sh depending on the folder structure and number and locations of the xmls. Please remove the base scenario_configuration.xml used to generate the scenario_configuration.xmls, or else one more job will be created in the .sh

Consider to improve this. 

Also check the cluster commands. Since most of the .sh is hard coded, have to be careful.

###### Finally please check manually to make it faultless ##############

##($command1 > /home/jolenscki/Documents/Shahriar/MATSim-UAM/input/scenarios/CCL_runtime_test/500/logfile_command1.log 2>&1)
#($command2 > /home/jolenscki/Documents/Shahriar/MATSim-UAM/input/scepid1=$! and pid2=$!narios/CCL_runtime_test/16000/logfile_command2.log 2>&1)
# Change the command format to this way removing the "&" and the pid1=$! and pid2=$! to make it simultaneous.







# Run the commands in parallel and redirect logs

($command1 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/1400/logfile_command1.log 2>&1) &
pid1=$!
($command2 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/800/logfile_command2.log 2>&1) &
pid2=$!
($command3 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/400/logfile_command3.log 2>&1) &
pid3=$!
($command4 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/1000/logfile_command4.log 2>&1) &
pid4=$!
($command5 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/1200/logfile_command5.log 2>&1) &
pid5=$!
($command6 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-0.1/600/logfile_command6.log 2>&1) &
pid6=$!

# Wait for commands 1 to 6 to finish
wait $pid1 $pid2 $pid3 $pid4 $pid5 $pid6


($command7 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/1400/logfile_command7.log 2>&1) &
pid7=$!
($command8 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/800/logfile_command8.log 2>&1) &
pid8=$!
($command9 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/400/logfile_command9.log 2>&1) &
pid9=$!
($command10 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/1000/logfile_command10.log 2>&1) &
pid10=$!
($command11 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/1200/logfile_command11.log 2>&1) &
pid11=$!
($command12 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/Gamma-test-0.1-detailed/-1.0/600/logfile_command12.log 2>&1) &
pid12=$!

# Wait for commands 7 to 12 to finish
wait $pid7 $pid8 $pid9 $pid10 $pid11 $pid12



