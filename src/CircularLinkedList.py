from .Node import Node

class CircularLinkedList:
    def __init__(self):
        self.tail = None

    def addNode(self, data):
        newTailNode = Node(data)

        if self.tail == None:
            self.tail = newTailNode
            newTailNode.next = self.tail
            newTailNode.last = self.tail
            return

        if self.tail != None:
            newTailNode.next = self.tail.next # new tail points forwards to head node
            newTailNode.last = self.tail # new tail points back to old tail

            self.tail.next = newTailNode # old tail points forwards to new tail
            newTailNode.next.last = newTailNode # head node points back to new tail
            
            self.tail = newTailNode

    def removeNode(self, node):
        if self.tail == None:
            return

        if self.tail == self.tail.next: # if there is only one node in the list
            self.tail = None
            return

        if node == self.tail:
            self.tail = node.last # tail pointer moved to new tail 

        lastNode = node.last
        nextNode = node.next

        lastNode.next = nextNode
        nextNode.last = lastNode

    def __repr__(self):
        stringRepr = ""

        if self.tail == None:
            return "List is empty"

        head = self.tail.next
        stringRepr += "(Head) " + str(head.data) + " -> "

        current = head.next
        while current != head:
            stringRepr += str(current.data) + " -> "
            current = current.next

        stringRepr += "(Head)"

        return stringRepr