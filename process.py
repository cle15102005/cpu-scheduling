class Process:
    def __init__(self, pid, arrival_time, burst_time, priority=0):
        self.id = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time    
        self.remain_time = burst_time
    
        self.priority = priority  
        self.time_in_queue = 0 
        
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0
        self.response_time = -1
    
    def is_finished(self):
        return self.remain_time == 0
    
    #run the process
    def run(self, current_time):
        if self.response_time == -1:
            self.response_time = current_time - self.arrival_time
            
        #reduce every 1 timestep
        if self.remain_time > 0:
            self.remain_time -= 1
        
        # check if finish
        if self.remain_time == 0:
            self.completion_time = current_time + 1
            return True
        return False
    
    #reset process state
    def reset(self):
        self.remain_time = self.burst_time
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0
        self.time_in_queue = 0
        self.response_time = -1