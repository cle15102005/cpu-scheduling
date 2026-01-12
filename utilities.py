def print_process_table(processes):
    """Prints a clear table of process details and calculated metrics."""
    print("\n" + "="*85)
    print(f"{'ID':<5} | {'Arrival':<8} | {'Burst':<8} | {'Finish':<8} | {'Turnaround':<12} | {'Waiting':<8} | {'Response':<8}")
    print("-" * 85)
    
    total_turnaround = 0
    total_waiting = 0
    total_response = 0
    
    for p in processes:
        # Calculate individual metrics if not already done
        if p.completion_time > 0:
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            
            # Response time should have been set during simulation
            # If not, it defaults to waiting time for non-preemptive (approx)
            if p.response_time == -1:
                 p.response_time = p.waiting_time

        # Add to totals
        total_turnaround += p.turnaround_time
        total_waiting += p.waiting_time
        total_response += p.response_time
        
        # Print Row
        print(f"{p.id:<5} | {p.arrival_time:<8} | {p.burst_time:<8} | {p.completion_time:<8} | {p.turnaround_time:<12} | {p.waiting_time:<8} | {p.response_time:<8}")

    # Calculate Averages
    n = len(processes)
    if n > 0:
        print("="*85)
        print(f"Average Turnaround Time: {total_turnaround / n:.2f}")
        print(f"Average Waiting Time:    {total_waiting / n:.2f}")
        print(f"Average Response Time:   {total_response / n:.2f}")
        print("="*85)

def reset_processes(processes):
    """
    Resets all processes to their original state.
    """
    for p in processes:
        p.reset()