import process, cpu, utilities
from scheduler import fcfs, mlfq, priority, rr, sjf

def run_simulation(algorithm, processes, my_cpu):
    current_time = 0
    completed_processes = []
    active_processes = [p for p in processes] 
    
    while len(completed_processes) < len(processes):
        #check Arrivals
        for p in active_processes:
            if p.arrival_time == current_time:
                algorithm.add_process(p)
        
        #logic & preemption
        if my_cpu.is_busy():
            current_process = my_cpu.current_process
            should_switch = algorithm.on_tick(current_process, 1)
            
            if current_process.is_finished() or should_switch:
                if current_process.is_finished():
                    completed_processes.append(current_process)
                    algorithm.on_completion(current_process)
                    my_cpu.current_process = None 
                else:
                    my_cpu.preempt()
        
        #assign CPU
        if not my_cpu.is_busy():
            next_p = algorithm.get_next_process()
            if next_p:
                my_cpu.assign_process(next_p)
        
        #tick
        my_cpu.tick(current_time)
        current_time += 1
        
    total_simulation_time = current_time
    busy_time = my_cpu.busy_time
    utilization = (busy_time / total_simulation_time) * 100
    print(f"CPU Utilization: {utilization:.2f}%")
    
if __name__ == '__main__':
    # Define processes 
    # TEST CASE 1: Responsiveness
    # P1 = Long Batch Job
    # P2 & P3 = Interactive/Short Jobs
    data_1 = [
        (1, 0, 60, 3), # Low Priority (for Priority Algo), Long Burst
        (2, 5, 2,  1), # High Priority, Short Burst (Arrives late)
        (3, 10, 2, 1)  # High Priority, Short Burst (Arrives late)
    ]

    # TEST CASE 2: Turnaround Efficiency
    # All arrive at time 0
    data_2 = [
        (1, 0, 25, 2), # Long
        (2, 0, 4,  1), # Short
        (3, 0, 8,  2)  # Medium
    ]

    # TEST CASE 3: Starvation & Aging
    # Note: P1 is the victim. P2-P6 keep the CPU busy.
    data_3 = [
        (1, 0, 20, 3),  # Victim (Low Priority 3)
        (2, 2, 15, 1),  # High Priority 1
        (3, 15, 15, 1), # Arrives before P2 finishes
        (4, 30, 15, 1), # Arrives before P3 finishes
        (5, 45, 15, 1)  # Keeps the CPU busy past 50 ticks
    ]

    # Defines schedulers
    algos = [
        ("FCFS", fcfs.FCFS()),
        ("SJF", sjf.SJF()),
        ("Priority", priority.PriorityScheduling()), 
        ("RR (Q=2)", rr.RR(quantum=2)),
        ("MLFQ", mlfq.MLFQ())
    ]

    for name, algo in algos:
        print(f"\n>>> Running {name} Simulation <<<")
        procs = [process.Process(pid, arr, bur, pri) for (pid, arr, bur, pri) in data_3]
        
        my_cpu = cpu.CPU()
        run_simulation(algo, procs, my_cpu)
        utilities.print_process_table(procs)
