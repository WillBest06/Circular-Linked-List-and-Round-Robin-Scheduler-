from .Node import Node

class CircularLinkedList:
    def __init__(self):
        self.tail = None

    def addNode(self, data):
        newTailNode = Node(data)

        if self.tail == None:
            self.tail = newTailNode
            newTailNode.next = self.tail

        if self.tail != None:
            head = self.tail.next # preserves the current head
            self.tail.next = newTailNode # inserts new node after old tail
            newTailNode.next = head # new tail now points to existing head
            self.tail = newTailNode # CLL now points to new tail

    def removeHeadNode(self):
        if self.tail == None:
            return

        if self.tail == self.tail.next: # if list has only one node
            self.tail = None
            return

        currentHead = self.tail.next
        self.tail.next = currentHead.next # sets new head to node after old head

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