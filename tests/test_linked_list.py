import unittest
from src.CircularLinkedList import CircularLinkedList

class CircularLinkedListTests(unittest.TestCase):
    # initialise CLL
    def test_CLL_init(self):
        testCLL = CircularLinkedList()
        self.assertEqual(testCLL.tail, None)
        self.assertEqual(str(testCLL), "List is empty")

    # add nodes
    def test_CLL_add_node_to_empty_list(self):
        testCLL = CircularLinkedList()

        testCLL.addNode("Example node")
        self.assertEqual(str(testCLL.tail), "Example node")

    def test_CLL_add_node_to_list(self):
        testCLL = CircularLinkedList()

        testCLL.addNode("Example node 1")
        testCLL.addNode("Example node 2")
        self.assertEqual(str(testCLL.tail), "Example node 2")

    # node removal
    def test_CLL_remove_head_node(self):
        testCLL = CircularLinkedList()
        testCLL.addNode("Example node")

        nodeToBeRemoved = testCLL.tail

        testCLL.removeNode(nodeToBeRemoved)

        self.assertEqual(testCLL.tail, None)
        self.assertEqual(str(testCLL), "List is empty")

    def test_CLL_remove_head_node_from_empty_CLL(self):
        testCLL = CircularLinkedList()

        testCLL.removeNode(testCLL.tail)

        self.assertEqual(testCLL.tail, None)
        self.assertEqual(str(testCLL), "List is empty")

    # CLL repr
    def test_CLL_repr_for_zero_nodes(self):
        testCLL = CircularLinkedList()

        self.assertEqual(str(testCLL), "List is empty")

    def test_CLL_repr_for_one_node(self):
        testCLL = CircularLinkedList()

        testCLL.addNode("Example node 1")

        self.assertEqual(str(testCLL), "(Head) Example node 1 -> (Head)")

if __name__ == '__main__':
    unittest.main()