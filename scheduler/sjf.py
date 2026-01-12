class SJF:
    def __init__(self):
        self.queue = []

    def add_process(self, process):
        self.queue.append(process)

    def get_next_process(self):
        if not self.queue:
            return None
        #return process with smallest total burst time
        return min(self.queue, key=lambda p: p.burst_time)

    def on_tick(self, current_process, time_ran):
        # SJF is non-preemptive
        return False

    def on_completion(self, process):
        if process in self.queue:
            self.queue.remove(process)