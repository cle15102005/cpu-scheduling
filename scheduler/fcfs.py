class FCFS:
    def __init__(self):
        self.queue = []

    def add_process(self, process):
        self.queue.append(process)

    def get_next_process(self):
        #return first arrived process
        if self.queue:
            return self.queue[0]
        return None

    def on_tick(self, current_process, time_ran):
        #FCFS is non-preemptive, never interrupt
        return False

    def on_completion(self, process):
        if process in self.queue:
            self.queue.remove(process)