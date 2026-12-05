
from .linked_list import Node


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self.size += 1

    def dequeue(self):
        """Remove and return the front value, or None if empty."""
        if self.front is None:
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return value

    def peek(self):
        return None if self.front is None else self.front.value

    def is_empty(self):
        return self.front is None

    def to_list(self):
        """Items from front to rear."""
        items, cur = [], self.front
        while cur:
            items.append(cur.value)
            cur = cur.next
        return items


class DNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def add_front(self, value):
        node = DNode(value)
        if self.front is None:
            self.front = self.rear = node
        else:
            node.next = self.front
            self.front.prev = node
            self.front = node
        self.size += 1

    def add_rear(self, value):
        node = DNode(value)
        if self.rear is None:
            self.front = self.rear = node
        else:
            node.prev = self.rear
            self.rear.next = node
            self.rear = node
        self.size += 1

    def remove_front(self):
        if self.front is None:
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        else:
            self.front.prev = None
        self.size -= 1
        return value

    def remove_rear(self):
        if self.rear is None:
            return None
        value = self.rear.value
        self.rear = self.rear.prev
        if self.rear is None:
            self.front = None
        else:
            self.rear.next = None
        self.size -= 1
        return value

    def is_empty(self):
        return self.front is None

    def to_list(self):
        """Items from front to rear."""
        items, cur = [], self.front
        while cur:
            items.append(cur.value)
            cur = cur.next
        return items
