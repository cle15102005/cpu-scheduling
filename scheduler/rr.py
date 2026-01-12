class RR:
    def __init__(self, quantum=2):
        self.queue = []
        self.quantum = quantum
        self.current_slice_time = 0 #tracks time used 

    def add_process(self, process):
        self.queue.append(process)

    def get_next_process(self):
        if self.queue:
            return self.queue[0]
        return None

    def on_tick(self, current_process, time_ran):
        self.current_slice_time += time_ran
       
        #if quantum exceeded
        if self.current_slice_time >= self.quantum:
            #rotate the queue
            if current_process in self.queue:
                self.queue.remove(current_process)
                self.queue.append(current_process)
            
            #reset slice timer
            self.current_slice_time = 0
            
            #signal to preempt
            return True
            
        return False

    def on_completion(self, process):
        if process in self.queue:
            self.queue.remove(process)
        #reset slice time because CPU is now free for next process
        self.current_slice_time = 0