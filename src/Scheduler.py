from time import sleep
from CircularLinkedList import CircularLinkedList
from exampleTasks import exampleTasks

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