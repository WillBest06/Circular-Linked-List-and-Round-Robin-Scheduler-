from Node import Node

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
            newTailNode.next = head # moves head pointer to after new tail
            self.tail = newTailNode # sets current tail to new tail

    def removeHeadNode(self):
        currentHead = self.tail.next
        self.tail.next = currentHead.next # sets new head to node after old head

    def __repr__(self):
        stringRepr = ""

        head = self.tail.next
        stringRepr += "(Head) " + str(head.data) + " -> "

        current = head.next
        while current != head:
            stringRepr += str(current.data) + " -> "
            current = current.next

        stringRepr += "(Head)"

        return stringRepr

myLL = CircularLinkedList()

myLL.addNode(1)
myLL.addNode(2)
myLL.addNode(3)

print(myLL.tail)
print(myLL.tail.next)
print(myLL.tail.next.next)

myLL.removeHeadNode()

print(myLL.tail)
print(myLL.tail.next)
print(myLL.tail.next.next)

print(myLL)