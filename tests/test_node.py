import unittest
from src.Node import Node

class NodeTests(unittest.TestCase):
    def test_node_init(self):
        testNode = Node("Example task")
        self.assertEqual(testNode.data, "Example task")
        self.assertEqual(testNode.next, None)
        self.assertEqual(testNode.last, None)

    def test_node_repr(self):
        testNode = Node("Task 1")

        self.assertEqual(str(testNode), "Task 1")

    def test_node_next_pointer_change(self):
        testNode = Node("Task 1")
        secondNode = Node("Task 2")

        testNode.next = secondNode

        self.assertEqual(str(testNode.next), "Task 2")

if __name__ == '__main__':
    unittest.main()