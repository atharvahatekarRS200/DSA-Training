# import math

# # Input
# n = int(input())
# areas = list(map(int, input().split()))

# count = 0

# # Check perfect square areas
# for area in areas:
#     if area < 0:
#         continue

#     root = math.isqrt(area)
#     if root * root == area:
#         count += 1

# # Output
# print(count)


class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


class Stack:
    def __init__(self):
        self.LinkedList = LinkedList()

    def isEmpty(self):
        if self.LinkedList.head == None:
            return True
        else:
            return False

    def push(self, value):
        node = Node(value)
        node.next = self.LinkedList.head
        self.LinkedList.head = node

    def pop(self):
        if self.isEmpty():
            return "There is no element in the stack"
        else:
            nodeValue = self.LinkedList.head.value
            self.LinkedList.head = self.LinkedList.head.next
            return nodeValue

    def peek(self):
        if self.isEmpty():
            return "There is no element in the stack"
        else:
            return self.LinkedList.head.value

    def delete(self):
        self.LinkedList.head = None


customStack = Stack()

print(customStack.isEmpty())

customStack.push(10)
customStack.push(20)
customStack.push(30)

print("Top element is:", customStack.peek())

print("Popped element:", customStack.pop())
print("Popped element:", customStack.pop())

print("Top element is:", customStack.peek())

customStack.delete()

print(customStack.isEmpty())
print(customStack.pop())

class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None

    def __str__(self):
        return str(self.value)
    class LinkedList:
        def __init__(self):
            self.head = None
            self.tail = None

        def __iter__(self):
            currentNode = self.head
            while currentNode:
                yield currentNode
                currentNode = currentNode.next
                