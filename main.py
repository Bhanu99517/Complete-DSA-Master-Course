"""
===============================================================================
                        COMPLETE DSA MASTER COURSE
                     BASIC → INTERMEDIATE → ADVANCED
                    (Learn by reading COMMENTS + CODE)

 Covers:
 1. Time & Space Complexity
 2. Arrays
 3. Recursion
 4. Sorting Algorithms
 5. Searching Algorithms
 6. Linked List
 7. Stack
 8. Queue
 9. Hash Table
 10. Trees
 11. Binary Search Tree
 12. Heap
 13. Graphs
 14. Dynamic Programming
===============================================================================
"""

# =============================================================================
# 1️⃣ TIME COMPLEXITY EXAMPLES
# =============================================================================

def constant_time(arr):
    # O(1)
    return arr[0]

def linear_time(arr):
    # O(n)
    for x in arr:
        print(x)

def quadratic_time(arr):
    # O(n^2)
    for i in arr:
        for j in arr:
            print(i, j)


# =============================================================================
# 2️⃣ ARRAYS
# =============================================================================

arr = [10, 20, 30, 40]

# Insert (O(n))
arr.insert(2, 25)

# Delete (O(n))
arr.remove(30)

# Access (O(1))
print("Array:", arr)


# =============================================================================
# 3️⃣ RECURSION
# =============================================================================

def factorial(n):
    # Base case
    if n == 1:
        return 1
    # Recursive case
    return n * factorial(n - 1)


print("Factorial:", factorial(5))


# =============================================================================
# 4️⃣ SORTING ALGORITHMS
# =============================================================================

# Bubble Sort O(n^2)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# Merge Sort O(n log n)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


print("Sorted:", merge_sort([5, 2, 8, 1]))


# =============================================================================
# 5️⃣ SEARCHING
# =============================================================================

# Linear Search O(n)
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# Binary Search O(log n)
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# =============================================================================
# 6️⃣ LINKED LIST
# =============================================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


ll = LinkedList()
ll.append(10)
ll.append(20)
ll.print_list()


# =============================================================================
# 7️⃣ STACK (LIFO)
# =============================================================================

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]


# =============================================================================
# 8️⃣ QUEUE (FIFO)
# =============================================================================

from collections import deque

queue = deque()
queue.append(1)
queue.append(2)
queue.popleft()


# =============================================================================
# 9️⃣ HASH TABLE (Dictionary)
# =============================================================================

hash_table = {}
hash_table["name"] = "Bhanu"
print("Hash Table:", hash_table)


# =============================================================================
# 🔟 BINARY TREE
# =============================================================================

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def inorder(root):
    if root:
        inorder(root.left)
        print(root.value)
        inorder(root.right)


root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
inorder(root)


# =============================================================================
# 1️⃣1️⃣ BINARY SEARCH TREE
# =============================================================================

def insert_bst(root, value):
    if root is None:
        return TreeNode(value)

    if value < root.value:
        root.left = insert_bst(root.left, value)
    else:
        root.right = insert_bst(root.right, value)

    return root


# =============================================================================
# 1️⃣2️⃣ HEAP (Min Heap)
# =============================================================================

import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 1)
heapq.heappush(heap, 3)

print("Min Heap:", heapq.heappop(heap))


# =============================================================================
# 1️⃣3️⃣ GRAPH (Adjacency List)
# =============================================================================

graph = {
    1: [2, 3],
    2: [4],
    3: [],
    4: []
}

# DFS
def dfs(node, visited=set()):
    if node not in visited:
        print(node)
        visited.add(node)
        for neighbor in graph[node]:
            dfs(neighbor, visited)


dfs(1)


# =============================================================================
# 1️⃣4️⃣ DYNAMIC PROGRAMMING (Fibonacci)
# =============================================================================

def fibonacci(n):
    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


print("Fibonacci:", fibonacci(10))
