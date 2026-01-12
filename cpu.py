class CPU:
    def __init__(self):
        self.current_process = None #current process that use CPU
        self.busy_time = 0 #for CPU usage calculation

    #check if CPU is used or not
    def is_busy(self):
        return self.current_process is not None

    #put process into CPU
    def assign_process(self, process):
        self.current_process = process

    #forcibly removes process from CPU and return the process
    def preempt(self):
        p = self.current_process
        self.current_process = None
        return p
    
    def tick(self, current_time):
        if self.current_process:
            self.busy_time += 1
            # Run the process
            finished = self.current_process.run(current_time)
            
            if finished:
                return self.current_process
                
        return None