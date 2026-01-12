class MLFQ:
    def __init__(self, boost_interval=50): 
        self.queues = [[], [], []]
        self.quantums = [2, 4, 8]
        self.time_tracker = {}
        self.boost_interval = boost_interval
        self.last_boost_time = 0

    def add_process(self, process):
        process.priority = 0 
        self.queues[0].append(process)  
        self.time_tracker[process.id] = 0

    def get_next_process(self):
        for q in self.queues:
            if q:
                return q[0]
        return None

    def on_completion(self, process):
        # Find which queue the process is in and remove it
        # We look at process.priority to know where it was
        if process in self.queues[process.priority]:
            self.queues[process.priority].remove(process)
        
        # Clean up tracker
        if process.id in self.time_tracker:
            del self.time_tracker[process.id]

    def on_tick(self, current_process, time_ran):
        self.last_boost_time += time_ran
        if self.last_boost_time >= self.boost_interval:
            self._boost_all_priorities()
            self.last_boost_time = 0
            
        pid = current_process.id
        self.time_tracker[pid] += time_ran
        priority = current_process.priority
        
        # If we are in a lower queue (1 or 2), check if someone appeared in a higher queue
        for higher_q in range(0, priority):
            if len(self.queues[higher_q]) > 0:
                return True # Stop current process immediately!

        limit = self.quantums[priority]
        if self.time_tracker[pid] >= limit:
            # 1. Remove from current queue
            if current_process in self.queues[priority]:
                self.queues[priority].remove(current_process)
            
            # 2. Demote (cap at lowest queue index 2)
            if priority < 2:
                current_process.priority += 1
            
            # 3. Add to new queue
            self.queues[current_process.priority].append(current_process)
            
            # 4. Reset tracker
            self.time_tracker[pid] = 0
            return True # Preempt because time slice finished
            
        return False
    
    def _boost_all_priorities(self):
        # Move everyone from Q1 and Q2 back to Q0
        for q_index in range(1, 3):
            while self.queues[q_index]:
                p = self.queues[q_index].pop(0)
                p.priority = 0
                self.queues[0].append(p)
                self.time_tracker[p.id] = 0