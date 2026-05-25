# class Tree:
#     def_init__(self, data)
#     self.data = data
#     self.child = []

# rootNode = Tree("Drinks")
# hot = Tree("Hot")
# cold = Tree("Cold")
# tea = Tree("Tea")
# coffee = Tree("Coffee")
# NonAlcoholic = Tree("Non-Alcoholic")
# Alcoholic = Tree("Alcoholic")

# rootNode.child.append(hot)
# rootNode.child.append(cold)


class Tree:
    def __init__(self, data):
        self.data = data
        self.child = []

    def __str__(self, level=0):
        ret = "\t" * level + repr(self.data) + "\n"
        for child in self.child:
            ret += child.__str__(level + 1)
        return ret

    def addChild(self, object):  
        self.child.append(object) 
        print("Tree node added successfully")

rootNode = Tree("Drinks")
hot = Tree("Hot")
cold = Tree("Cold")
Tea = Tree("Tea")
Coffee = Tree("Coffee")
NonAlcoholic = Tree("Non-Alcoholic")
Alcoholic = Tree("Alcoholic")

rootNode.addChild(hot)
rootNode.addChild(cold)
hot.addChild(Tea)
hot.addChild(Coffee)
cold.addChild(NonAlcoholic)
cold.addChild(Alcoholic)

print(rootNode)

# Tree Node Example in Python

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Creating Nodes
N1 = Node("N1")
N2 = Node("N2")
N3 = Node("N3")
N4 = Node("N4")
N5 = Node("N5")
N6 = Node("N6")
N7 = Node("N7")
N8 = Node("N8")

# Connecting Nodes
N1.left = N2
N1.right = N3

N2.left = N4
N2.right = N5

N3.right = N6

N4.left = N7
N4.right = N8


# Function to print tree (Preorder Traversal)
def preorder(node):
    if node:
        print(node.value, end=" ")
        preorder(node.left)
        preorder(node.right)

print("Preorder Traversal of Tree:")
preorder(N1) 


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None  # Step 1: A new node initially points to None

class LinkedList:
    def __init__(self):
        self.head = None  # The list starts empty

    def insert_at_tail(self, data):
        new_node = Node(data)

        # Step 2: Handle the empty list edge case
        if self.head is None:
            self.head = new_node
            return

        # Step 3: Traverse starting from the head to find the last node
        current = self.head
        while current.next is not None:
            current = current.next

        # Step 4: Link the old tail's next pointer to our new node
        current.next = new_node

    def display(self):
        """Helper method to print the list elements sequentially."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

# --- Example Usage ---
if __name__ == "__main__":
    llist = LinkedList()
    
    llist.insert_at_tail(10)
    llist.insert_at_tail(20)
    llist.insert_at_tail(30)
    
    # Visual Output: 10 -> 20 -> 30 -> None
    llist.display()

#array rotation
def rotate_array(arr, k):
    n = len(arr)
    k = k % n  # Handle cases where k > n
    return arr[-k:] + arr[:-k]
# Example usage
arr = [1, 2, 3, 4, 5]
k = 2
rotated_arr = rotate_array(arr, k)
print(rotated_arr)  # Output: [4, 5, 1, 2, 3]

# largest subarray with sum zero
def largest_zero_sum_subarray(arr):
    sum_index_map = {}
    max_length = 0
    current_sum = 0

    for i in range(len(arr)):
        current_sum += arr[i]

        if current_sum == 0:
            max_length = i + 1
        elif current_sum in sum_index_map:
            max_length = max(max_length, i - sum_index_map[current_sum])
        else:
            sum_index_map[current_sum] = i

    return max_length
# Example usage
arr = [1, -1, 3, 2, -2, 5, -3]
result = largest_zero_sum_subarray(arr)
print(result)  # Output: 5 (subarray [3, 2, -2, 5, -3])

#remove leading zeros from a list of integers
def remove_leading_zeros(arr):
    while arr and arr[0] == 0:
        arr.pop(0)
    return arr
# Example usage
arr = [0, 0, 1, 2, 3]
result = remove_leading_zeros(arr)
print(result)  # Output: [1, 2, 3]

#find the first missing positive integer in an array
def first_missing_positive(arr):
    n = len(arr)
    for i in range(n):
        while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            arr[arr[i] - 1], arr[i] = arr[i], arr[arr[i] - 1]

    for i in range(n):
        if arr[i] != i + 1:
            return i + 1
    return n + 1
# Example usage
arr = [3, 4, -1, 1]
result = first_missing_positive(arr)
print(result)  # Output: 2

#Find the Smallest Missing Positive Integer in an Array
def smallest_missing_positive(arr):
    n = len(arr)
    for i in range(n):
        while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            arr[arr[i] - 1], arr[i] = arr[i], arr[arr[i] - 1]

    for i in range(n):
        if arr[i] != i + 1:
            return i + 1
    return n + 1
# Example usage
arr = [3, 4, -1, 1]
result = smallest_missing_positive(arr)
print(result)  # Output: 2

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert value in BST
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    # Search value in BST
    def search(self, data):
        current = self.root

        while current is not None:
            if data == current.data:
                return True

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        return False

    # Inorder: Left -> Root -> Right
    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    # Preorder: Root -> Left -> Right
    def preorder(self, node):
        if node is None:
            return

        print(node.data, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    # Postorder: Left -> Right -> Root
    def postorder(self, node):
        if node is None:
            return

        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data, end=" ")


# Create BST object
tree = BST()

# Insert values
tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)
tree.insert(60)
tree.insert(80)

print("Inorder Traversal:")
tree.inorder(tree.root)

print("\nPreorder Traversal:")
tree.preorder(tree.root)

print("\nPostorder Traversal:")
tree.postorder(tree.root)

print("\nSearch 40:", tree.search(40))
print("Search 100:", tree.search(100))


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def inorder(root):
    if root is None:
        return

    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)


def preorder(root):
    if root is None:
        return

    print(root.data, end=" ")
    preorder(root.left)
    preorder(root.right)


def postorder(root):
    if root is None:
        return

    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")


# Search node in BST
def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True

    elif key < root.data:
        return search(root.left, key)

    else:
        return search(root.right, key)


class BSTNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None


# Insert node in BST
def insertNode(rootNode, nodeValue):
    if rootNode.data is None:
        rootNode.data = nodeValue

    elif nodeValue <= rootNode.data:
        if rootNode.leftChild is None:
            rootNode.leftChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftChild, nodeValue)

    else:
        if rootNode.rightChild is None:
            rootNode.rightChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild, nodeValue)

    return "The node has been inserted successfully"


# Search node in BST
def searchNode(rootNode, nodeValue):
    if rootNode is None:
        print("The value is not found")
        return

    if rootNode.data == nodeValue:
        print("The value is found")

    elif nodeValue < rootNode.data:
        if rootNode.leftChild is None:
            print("The value is not found")
        else:
            searchNode(rootNode.leftChild, nodeValue)

    else:
        if rootNode.rightChild is None:
            print("The value is not found")
        else:
            searchNode(rootNode.rightChild, nodeValue)


# Preorder Traversal: Root -> Left -> Right
def preOrderTraversal(rootNode):
    if rootNode is None:
        return

    print(rootNode.data, end=" ")
    preOrderTraversal(rootNode.leftChild)
    preOrderTraversal(rootNode.rightChild)


# Inorder Traversal: Left -> Root -> Right
def inOrderTraversal(rootNode):
    if rootNode is None:
        return

    inOrderTraversal(rootNode.leftChild)
    print(rootNode.data, end=" ")
    inOrderTraversal(rootNode.rightChild)


# Postorder Traversal: Left -> Right -> Root
def postOrderTraversal(rootNode):
    if rootNode is None:
        return

    postOrderTraversal(rootNode.leftChild)
    postOrderTraversal(rootNode.rightChild)
    print(rootNode.data, end=" ")


# Create root node
rootNode = BSTNode(70)

# Insert nodes according to your tree image
insertNode(rootNode, 50)
insertNode(rootNode, 90)
insertNode(rootNode, 30)
insertNode(rootNode, 60)
insertNode(rootNode, 80)
insertNode(rootNode, 100)
insertNode(rootNode, 20)
insertNode(rootNode, 40)
insertNode(rootNode, 10)


print("Inorder Traversal:")
inOrderTraversal(rootNode)

print("\nPreorder Traversal:")
preOrderTraversal(rootNode)

print("\nPostorder Traversal:")
postOrderTraversal(rootNode)


print("\n\nSearch Result:")
searchNode(rootNode, 40)

# a = int(input("Enter a number to search: "))
# b = int(input("Enter a number to search: "))
# try:
#     print(a/b)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except ValueError:
#     print("Invalid input, please enter a number")

# import logging

# logging.basicConfig(filename="newfile.txt", level=logging.DEBUG)

# try:
#     a = int(input("enter first integer no"))
#     b = int(input("enter second integer no"))
#     print(a / b)

# except (ZeroDivisionError, ValueError) as message:
#     print(message)
#     logging.exception(message)

# print("Logging Level is set up. Check 'newfile.txt' for log details.")

# import csv
# a = csv.writer()
# a.writerow(["EmpId", "EmpName", "Empage"])

# import csv

# # Open employee.csv file in append mode
# f = open("employee.csv", "a", newline="")

# # Create csv writer object
# a = csv.writer(f)

# # Uncomment this line only one time to add headings
# # a.writerow(["EmpID", "Emp Name", "Emp Age"])

# # Taking employee details from user
# empid = int(input("Enter your EmpID: "))
# empName = input("Enter employee name: ")
# age = int(input("Enter employee age: "))

# # Writing data into CSV file
# a.writerow([empid, empName, age])

# # Closing the file
# f.close()

# print("File has been created and data inserted successfully.")

import csv

# Open CSV file in append mode
f = open("student.csv", "a", newline="")

# Create CSV writer object
writer = csv.writer(f)

# Column names
writer.writerow([
    "studId",
    "studName",
    "phy",
    "Chem",
    "math",
    "Total",
    "Percentage",
    "Result"
])

# Taking input from user
studId = int(input("Enter Student ID: "))
studName = input("Enter Student Name: ")

phy = int(input("Enter Physics Marks: "))
chem = int(input("Enter Chemistry Marks: "))
math = int(input("Enter Math Marks: "))

# Calculate total
total = phy + chem + math

# Calculate percentage
percentage = total / 3

# Check pass or fail condition
if phy >= 40 and chem >= 40 and math >= 40:
    result = "Pass"
else:
    result = "Fail"

# Write student data into CSV file
writer.writerow([
    studId,
    studName,
    phy,
    chem,
    math,
    total,
    percentage,
    result
])

# Close the file
f.close()

print("Student record has been created successfully.")