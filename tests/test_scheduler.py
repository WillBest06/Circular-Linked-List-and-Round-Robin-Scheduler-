import unittest
from src.Scheduler import Scheduler
from src.exampleTasks import exampleTasks

class SchedulerTests(unittest.TestCase):
    # initialise Scheduler
    def test_Scheduler_init(self):
        testScheduler = Scheduler()
        self.assertEqual(str(testScheduler.queue), "List is empty")

    # add task
    def test_Scheduler_add_task(self):
        exampleTaskData = {"process": "P1: Data analysis", "execution_time": 3, "allocated_time": 0}
        testScheduler = Scheduler()
        testScheduler.addNewTask(exampleTaskData)
        self.assertEqual(str(testScheduler.queue), f"(Head) {exampleTaskData} -> (Head)")

    def test_Scheduler_add_task_invalid_format(self):
        testScheduler = Scheduler()

        with self.assertRaises(TypeError):
            testScheduler.addNewTask("Invalid format")

        self.assertEqual(str(testScheduler.queue), "List is empty")

    # action task
    def test_Scheduler_action_next_task(self):
        testScheduler = Scheduler()
        exampleTaskData = {"process": "P1: Data analysis", "execution_time": 1, "allocated_time": 0}
        testScheduler.addNewTask(exampleTaskData)
        testScheduler.actionNextTask()

        self.assertEqual(str(testScheduler.queue), "List is empty")

    def test_Scheduler_action_next_task_for_empty_queue(self):
        testScheduler = Scheduler()

        testScheduler.actionNextTask()

        self.assertEqual(str(testScheduler.queue), "List is empty")  

    # action all tasks
    def test_Scheduler_action_all_tasks(self):
        testScheduler = Scheduler(100)
        exampleTasks = [{"process": "P1: Data analysis", "execution_time": 1, "allocated_time": 0}, {"process": "P2: Web server request", "execution_time": 1, "allocated_time": 0},]
        
        for task in exampleTasks:
            testScheduler.addNewTask(task)

        testScheduler.actionAllTasks()

        self.assertEqual(str(testScheduler.queue), "List is empty")

    def test_Scheduler_action_all_tasks_on_empty_queue(self):
        testScheduler = Scheduler()

        testScheduler.actionAllTasks()

        self.assertEqual(str(testScheduler.queue), "List is empty")

    # run mock 
    def test_Scheduler_run_mock(self):
        testScheduler = Scheduler(100) 

        for task in exampleTasks:
            testScheduler.addNewTask(task)
        
        testScheduler.actionAllTasks()

if __name__ == '__main__':
    unittest.main()