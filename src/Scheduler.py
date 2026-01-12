from time import sleep
from .CircularLinkedList import CircularLinkedList
from .exampleTasks import exampleTasks

class Scheduler:
    def __init__(self, taskSpeedModifier=1):
        self.queue = CircularLinkedList()
        self.taskSpeedModifier = taskSpeedModifier

    def addNewTask(self, taskData=None):
        if type(taskData) != dict:
            raise TypeError("Task must be a dictionary with keys 'process' and 'time'")

        self.queue.addNode(taskData)

    def actionNextTask(self):
        if self.queue.tail == None:
            return

        task = self.queue.tail.next
        taskTime = int(task.data["time"])
        taskProcess = task.data["process"]
        sleep(taskTime / self.taskSpeedModifier)
        print(f"{taskProcess} complete. ({taskTime}s) ")
        self.queue.removeHeadNode()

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