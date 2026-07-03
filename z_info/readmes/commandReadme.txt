sbatch demand_gen.sh 
squeue --cluster=cm2_tiny
git pull origin master
scancel --cluster=cm4_tiny 600379
sstat -j 600380
squeue --cluster=cm2_tiny --start -j 600590

To get info on finsihed job
 sacct -j 308398 --format=JobID,JobName,MaxRSS,Elapsed,AveCPU

To get info on running job
sstat -j <job_id> --format=JobID,AveCPU,AveRSS,MaxRSS



600592 600590