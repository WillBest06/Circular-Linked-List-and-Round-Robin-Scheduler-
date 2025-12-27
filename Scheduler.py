from time import sleep
from CircularLinkedList import CircularLinkedList

class Scheduler:
    def __init__(self):
        self.queue = CircularLinkedList()

    def addNewTask(self, taskData):
        self.queue.addNode(taskData)

    def actionNextTask(self):
        task = self.queue.tail.next
        taskTime = int(task.data["time"])
        taskProcess = task.data["process"]
        sleep(taskTime)
        print(f"{taskProcess} complete. ({taskTime}s) ")
        self.queue.removeHeadNode()

    def actionAllTasks(self):
        while self.queue.tail != None:
            self.actionNextTask()

        sleep(1)
        print("\nAll tasks have been actioned!")

s = Scheduler()

task = {"time": 1, "process": "Data analysis" }
task2 = {"time": 2, "process": "Data analysis" }
s.addNewTask(task)
s.addNewTask(task2)
s.actionAllTasks()