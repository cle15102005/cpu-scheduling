class PriorityScheduling:
    def __init__(self):
        self.queue = []

    def add_process(self, process):
        self.queue.append(process)
        self.queue.sort(key=lambda p: p.priority)

    def get_next_process(self):
        if self.queue:
            return self.queue[0]
        return None

    def on_tick(self, current_process, time_ran):
        # Non-preemptive version usually
        return False 

    def on_completion(self, process):
        if process in self.queue:
            self.queue.remove(process)