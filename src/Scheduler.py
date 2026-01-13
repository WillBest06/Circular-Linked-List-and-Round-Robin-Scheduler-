from time import sleep
from .CircularLinkedList import CircularLinkedList
from .exampleTasks import exampleTasks

class Scheduler:
    def __init__(self, schedulerSpeedModifier=1):
        self.queue = CircularLinkedList()
        self.schedulerSpeedModifier = schedulerSpeedModifier
        self.currentTask = self.queue.tail

    def addNewTask(self, taskData=None):
        if type(taskData) != dict:
            raise TypeError("Task must be a dictionary with keys 'process', 'execution_time' and 'allocated_time")

        self.queue.addNode(taskData)
        self.currentTask = self.queue.tail.next

    def actionNextTask(self):
        if self.queue.tail == None:
            return

        task = self.currentTask
        
        sleep(1 / self.schedulerSpeedModifier)
        task.data["allocated_time"] += 1

        executionTime = int(task.data["execution_time"])
        allocated_time = int(task.data["allocated_time"])

        if executionTime == allocated_time:
            taskProcess = task.data["process"]
            print(f"{taskProcess} complete. ({executionTime}s) ")
            self.queue.removeNode(task)

        self.currentTask = self.currentTask.next

    def actionAllTasks(self):
        print()

        while self.queue.tail != None:
            self.actionNextTask()

        sleep(1)
        print("\nAll tasks have been actioned!\n")

    def run(self):
        for task in exampleTasks:
            self.addNewTask(task)
        
        self.actionAllTasks()

if __name__ == "__main__":
    s = Scheduler()
    s.run()