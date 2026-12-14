def job_Schedule(jobs):
    jobs.sort(key=lambda x: x[2], reverse=True)
    n=len(jobs)
    max_deadline=max(job[1] for job in jobs)
    job_array=[-1]*max_deadline
    for job_id,deadline,profit in jobs:
        for slots in range(deadline-1,-1,-1):
            if (job_array[slots]==-1):
                job_array[slots]=job_id
                break
    return job_array
                

jobs=[('j1',3,40), ('j2',2,10), ('j3',4,60), ('j4',2,10), ('j5',2,10)]
print(job_Schedule(jobs))