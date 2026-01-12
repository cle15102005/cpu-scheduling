# TEST CASE 1: Responsiveness
# P1 = Long Batch Job
# P2 & P3 = Interactive/Short Jobs
data = [
    (1, 0, 60, 3), # Low Priority (for Priority Algo), Long Burst
    (2, 5, 2,  1), # High Priority, Short Burst (Arrives late)
    (3, 10, 2, 1)  # High Priority, Short Burst (Arrives late)
]

# TEST CASE 2: Turnaround Efficiency
# All arrive at time 0
data = [
    (1, 0, 25, 2), # Long
    (2, 0, 4,  1), # Short
    (3, 0, 8,  2)  # Medium
]

# TEST CASE 3: Starvation & Aging
# Note: P1 is the victim. P2-P6 keep the CPU busy.
data = [
    (1, 0, 20, 3),  # Victim (Low Priority 3)
    (2, 2, 15, 1),  # High Priority 1
    (3, 15, 15, 1), # Arrives before P2 finishes
    (4, 30, 15, 1), # Arrives before P3 finishes
    (5, 45, 15, 1)  # Keeps the CPU busy past 50 ticks
]