#!/bin/bash
#SBATCH -o ./logfile_%x_%j_%N.log
#SBATCH -J gamma-10y
#SBATCH --get-user-env
#SBATCH --clusters=inter
#SBATCH --partition=cm4_inter_large_mem
#SBATCH --ntasks=36
#SBATCH --nodes=1
#SBATCH --cpus-per-task=8
#SBATCH --export=none
#SBATCH --mail-type=end
#SBATCH --mail-user=shahriar.zame@tum.de
#SBATCH --time=42:59:59

date
hostname

classpath="../../../../matsim-uam-3.0.0-jar-with-dependencies.jar"

echo "***"
echo "classpath: $classpath"
echo "***"

# java command
java_command="java -Djava.awt.headless=true -Xmx33G -cp $classpath --add-opens java.base/java.lang=ALL-UNNAMED"


# commands
command1="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/500/scenario_configuration.xml"
command2="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/400/scenario_configuration.xml"
command3="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/300/scenario_configuration.xml"
command4="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/200/scenario_configuration.xml"
command5="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/600/scenario_configuration.xml"
command6="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/500/scenario_configuration.xml"
command7="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/400/scenario_configuration.xml"
command8="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/300/scenario_configuration.xml"
command9="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/200/scenario_configuration.xml"
command10="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/100/scenario_configuration.xml"
command11="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/600/scenario_configuration.xml"
command12="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/100/scenario_configuration.xml"
command13="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/500/scenario_configuration.xml"
command14="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/400/scenario_configuration.xml"
command15="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/300/scenario_configuration.xml"
command16="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/200/scenario_configuration.xml"
command17="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/100/scenario_configuration.xml"
command18="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/600/scenario_configuration.xml"
command19="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/500/scenario_configuration.xml"
command20="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/400/scenario_configuration.xml"
command21="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/300/scenario_configuration.xml"
command22="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/200/scenario_configuration.xml"
command23="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/100/scenario_configuration.xml"
command24="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/600/scenario_configuration.xml"
command25="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/500/scenario_configuration.xml"
command26="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/400/scenario_configuration.xml"
command27="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/300/scenario_configuration.xml"
command28="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/200/scenario_configuration.xml"
command29="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/100/scenario_configuration.xml"
command30="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/600/scenario_configuration.xml"
command31="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/500/scenario_configuration.xml"
command32="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/400/scenario_configuration.xml"
command33="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/300/scenario_configuration.xml"
command34="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/200/scenario_configuration.xml"
command35="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/100/scenario_configuration.xml"
command36="$java_command net.bhl.matsim.uam.optimization.SimulatedAnnealingForPartD ../../../basic/optimization_trips_input.csv ../../../basic/config_munich.xml ../../../basic/vertiport_candidates_1hcap_36hcost_10y.csv /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/600/scenario_configuration.xml"
echo "command 1 is $command1"
echo "command 2 is $command2"
echo "command 3 is $command3"
echo "command 4 is $command4"
echo "command 5 is $command5"
echo "command 6 is $command6"
echo "command 7 is $command7"
echo "command 8 is $command8"
echo "command 9 is $command9"
echo "command 10 is $command10"
echo "command 11 is $command11"
echo "command 12 is $command12"
echo "command 13 is $command13"
echo "command 14 is $command14"
echo "command 15 is $command15"
echo "command 16 is $command16"
echo "command 17 is $command17"
echo "command 18 is $command18"
echo "command 19 is $command19"
echo "command 20 is $command20"
echo "command 21 is $command21"
echo "command 22 is $command22"
echo "command 23 is $command23"
echo "command 24 is $command24"
echo "command 25 is $command25"
echo "command 26 is $command26"
echo "command 27 is $command27"
echo "command 28 is $command28"
echo "command 29 is $command29"
echo "command 30 is $command30"
echo "command 31 is $command31"
echo "command 32 is $command32"
echo "command 33 is $command33"
echo "command 34 is $command34"
echo "command 35 is $command35"
echo "command 36 is $command36"

echo ""
echo "using alternative java"
module load openjdk/11
java -version

# Run the commands in parallel and redirect logs
($command1 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/500/logfile_command1.log 2>&1) &
pid1=$!
($command2 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/400/logfile_command2.log 2>&1) &
pid2=$!
($command3 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/300/logfile_command3.log 2>&1) &
pid3=$!
($command4 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/200/logfile_command4.log 2>&1) &
pid4=$!
($command5 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-0.1/600/logfile_command5.log 2>&1) &
pid5=$!
($command6 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/500/logfile_command6.log 2>&1) &
pid6=$!
($command7 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/400/logfile_command7.log 2>&1) &
pid7=$!
($command8 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/300/logfile_command8.log 2>&1) &
pid8=$!
($command9 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/200/logfile_command9.log 2>&1) &
pid9=$!
($command10 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/100/logfile_command10.log 2>&1) &
pid10=$!
($command11 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-100.0/600/logfile_command11.log 2>&1) &
pid11=$!
($command12 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/100/logfile_command12.log 2>&1) &
pid12=$!
($command13 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/500/logfile_command13.log 2>&1) &
pid13=$!
($command14 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/400/logfile_command14.log 2>&1) &
pid14=$!
($command15 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/300/logfile_command15.log 2>&1) &
pid15=$!
($command16 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/200/logfile_command16.log 2>&1) &
pid16=$!
($command17 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/100/logfile_command17.log 2>&1) &
pid17=$!
($command18 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10.0/600/logfile_command18.log 2>&1) &
pid18=$!
($command19 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/500/logfile_command19.log 2>&1) &
pid19=$!
($command20 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/400/logfile_command20.log 2>&1) &
pid20=$!
($command21 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/300/logfile_command21.log 2>&1) &
pid21=$!
($command22 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/200/logfile_command22.log 2>&1) &
pid22=$!
($command23 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/100/logfile_command23.log 2>&1) &
pid23=$!
($command24 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-10000.0/600/logfile_command24.log 2>&1) &
pid24=$!
($command25 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/500/logfile_command25.log 2>&1) &
pid25=$!
($command26 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/400/logfile_command26.log 2>&1) &
pid26=$!
($command27 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/300/logfile_command27.log 2>&1) &
pid27=$!
($command28 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/200/logfile_command28.log 2>&1) &
pid28=$!
($command29 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/100/logfile_command29.log 2>&1) &
pid29=$!
($command30 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1000.0/600/logfile_command30.log 2>&1) &
pid30=$!
($command31 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/500/logfile_command31.log 2>&1) &
pid31=$!
($command32 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/400/logfile_command32.log 2>&1) &
pid32=$!
($command33 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/300/logfile_command33.log 2>&1) &
pid33=$!
($command34 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/200/logfile_command34.log 2>&1) &
pid34=$!
($command35 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/100/logfile_command35.log 2>&1) &
pid35=$!
($command36 > /dss/dssfs02/lwp-dss-0001/pr74mo/pr74mo-dss-0000/master-thesis-projects/Shahriar/MATSim-UAM/input/scenarios/test/-1.0/600/logfile_command36.log 2>&1) &
pid36=$!

# Wait for all commands to complete
wait

echo "All commands have completed."
