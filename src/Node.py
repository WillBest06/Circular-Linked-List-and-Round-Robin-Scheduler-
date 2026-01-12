class Node:
    def __init__(self, data):
        self.data = data
        self.last = None
        self.next = None

    def __repr__(self):
        return str(self.data)

    