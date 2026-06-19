import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from placement.models import PlacementQuestion

questions = [
    {
        "question": "What is the time complexity of searching for an element in a balanced binary search tree (BST)?",
        "option_a": "O(1)", "option_b": "O(log n)", "option_c": "O(n)", "option_d": "O(n log n)",
        "correct_answer": "B", "topic": "TREES", "explanation": "In a balanced BST, the height is bounded by O(log n), so search takes O(log n) time.", "order": 1
    },
    {
        "question": "Which data structure is most suitable for implementing Breadth-First Search (BFS) in a graph?",
        "option_a": "Stack", "option_b": "Queue", "option_c": "Priority Queue", "option_d": "Hash Table",
        "correct_answer": "B", "topic": "GRAPHS", "explanation": "BFS uses a Queue to explore neighbors level by level.", "order": 2
    },
    {
        "question": "What is the primary advantage of Dynamic Programming over naive Recursion?",
        "option_a": "It uses less memory", "option_b": "It avoids recomputing overlapping subproblems", "option_c": "It is easier to implement", "option_d": "It guarantees an O(1) time complexity",
        "correct_answer": "B", "topic": "DP", "explanation": "DP stores the results of subproblems (memoization/tabulation) to avoid redundant computations.", "order": 3
    },
    {
        "question": "Which sorting algorithm has a worst-case time complexity of O(n log n)?",
        "option_a": "Quick Sort", "option_b": "Merge Sort", "option_c": "Bubble Sort", "option_d": "Insertion Sort",
        "correct_answer": "B", "topic": "SORTING", "explanation": "Merge sort guarantees O(n log n) in all cases, while Quick sort can degrade to O(n^2).", "order": 4
    },
    {
        "question": "Given an array of size N containing numbers from 1 to N+1 with one missing number, what is the most optimal way to find the missing number?",
        "option_a": "Sort the array and check for the gap", "option_b": "Use a Hash Set", "option_c": "Calculate the sum of first N+1 natural numbers and subtract the array sum", "option_d": "Use nested loops to check each number",
        "correct_answer": "C", "topic": "MATH", "explanation": "Using the sum formula (N+1)(N+2)/2 and subtracting the array sum takes O(N) time and O(1) space.", "order": 5
    },
    {
        "question": "Dijkstra's Algorithm is used to solve which problem?",
        "option_a": "All-Pairs Shortest Path", "option_b": "Single-Source Shortest Path on graphs with non-negative weights", "option_c": "Minimum Spanning Tree", "option_d": "Maximum Flow",
        "correct_answer": "B", "topic": "GRAPHS", "explanation": "Dijkstra finds the shortest path from a single source to all other nodes in a graph with non-negative weights.", "order": 6
    },
    {
        "question": "Which of the following is an example of a greedy algorithm?",
        "option_a": "Fibonacci Sequence using Memoization", "option_b": "Kruskal's Minimum Spanning Tree Algorithm", "option_c": "Floyd-Warshall Algorithm", "option_d": "Binary Search",
        "correct_answer": "B", "topic": "GREEDY", "explanation": "Kruskal's algorithm greedily picks the edge with the smallest weight that doesn't form a cycle.", "order": 7
    },
    {
        "question": "What is the maximum number of nodes in a binary tree of height H (where a single node has height 1)?",
        "option_a": "2^H", "option_b": "2^(H-1)", "option_c": "2^H - 1", "option_d": "2^(H+1) - 1",
        "correct_answer": "C", "topic": "TREES", "explanation": "A full binary tree of height H has 2^H - 1 nodes.", "order": 8
    },
    {
        "question": "Which string matching algorithm uses a prefix array (also known as LPS array) to avoid unnecessary comparisons?",
        "option_a": "Rabin-Karp", "option_b": "Boyer-Moore", "option_c": "KMP (Knuth-Morris-Pratt)", "option_d": "Naive String Matching",
        "correct_answer": "C", "topic": "STRINGS", "explanation": "The KMP algorithm uses the Longest Proper Prefix which is also Suffix (LPS) array to achieve O(N+M) time complexity.", "order": 9
    },
    {
        "question": "In the classical 0/1 Knapsack problem, which approach guarantees the optimal solution?",
        "option_a": "Greedy (picking items by max value/weight ratio)", "option_b": "Dynamic Programming", "option_c": "Breadth-First Search", "option_d": "Sorting by weight",
        "correct_answer": "B", "topic": "DP", "explanation": "0/1 Knapsack cannot be solved optimally with a Greedy approach; it requires Dynamic Programming.", "order": 10
    },
    {
        "question": "What does a Topological Sort of a Directed Acyclic Graph (DAG) produce?",
        "option_a": "A linear ordering of vertices such that for every directed edge u->v, u comes before v", "option_b": "The shortest path from a source to all nodes", "option_c": "The minimum spanning tree of the graph", "option_d": "A partition of the graph into strongly connected components",
        "correct_answer": "A", "topic": "GRAPHS", "explanation": "Topological sort orders the vertices so all directed edges point from left to right.", "order": 11
    },
    {
        "question": "To efficiently find the Lowest Common Ancestor (LCA) of two nodes in a tree, which technique is often used along with preprocessing?",
        "option_a": "Binary Lifting", "option_b": "Dijkstra's Algorithm", "option_c": "Floyd-Warshall", "option_d": "Kruskal's Algorithm",
        "correct_answer": "A", "topic": "TREES", "explanation": "Binary Lifting allows answering LCA queries in O(log N) time after O(N log N) preprocessing.", "order": 12
    },
    {
        "question": "Which data structure is optimal for maintaining a dynamic set of elements to quickly query the minimum or maximum element?",
        "option_a": "Linked List", "option_b": "Array", "option_c": "Heap (Priority Queue)", "option_d": "Stack",
        "correct_answer": "C", "topic": "ARRAYS", "explanation": "A Heap allows insertion and extraction of the min/max element in O(log N) time.", "order": 13
    },
    {
        "question": "If you need to answer multiple range sum queries on an array that is also being updated, which data structure should you use?",
        "option_a": "Prefix Sum Array", "option_b": "Segment Tree or Fenwick Tree (BIT)", "option_c": "Hash Table", "option_d": "Binary Search Tree",
        "correct_answer": "B", "topic": "ARRAYS", "explanation": "Segment Trees and Fenwick Trees support both point updates and range queries in O(log N) time.", "order": 14
    },
    {
        "question": "What is the time complexity of the Euclidean algorithm to find the Greatest Common Divisor (GCD) of two numbers A and B?",
        "option_a": "O(A + B)", "option_b": "O(A * B)", "option_c": "O(log(min(A, B)))", "option_d": "O(1)",
        "correct_answer": "C", "topic": "MATH", "explanation": "The Euclidean algorithm halves the numbers in every two steps, taking logarithmic time.", "order": 15
    },
    {
        "question": "What is the Longest Increasing Subsequence (LIS) time complexity if optimized with Binary Search?",
        "option_a": "O(n^2)", "option_b": "O(n log n)", "option_c": "O(n)", "option_d": "O(log n)",
        "correct_answer": "B", "topic": "DP", "explanation": "The DP approach combined with Binary Search finds the LIS in O(n log n).", "order": 16
    },
    {
        "question": "A Trie (Prefix Tree) is most commonly used for which type of problem?",
        "option_a": "Shortest path finding", "option_b": "Minimum spanning tree", "option_c": "String dictionary operations (like autocomplete)", "option_d": "Matrix multiplication",
        "correct_answer": "C", "topic": "STRINGS", "explanation": "Tries are extremely efficient for prefix-based string queries and dictionary operations.", "order": 17
    },
    {
        "question": "In graph theory, what is a Bipartite Graph?",
        "option_a": "A graph with exactly two connected components", "option_b": "A graph whose vertices can be divided into two disjoint sets where no two graph vertices within the same set are adjacent", "option_c": "A graph where all vertices have a degree of 2", "option_d": "A graph that contains no cycles",
        "correct_answer": "B", "topic": "GRAPHS", "explanation": "A Bipartite Graph can be colored with exactly two colors such that no two adjacent nodes have the same color.", "order": 18
    },
    {
        "question": "Which algorithmic paradigm is generally used to solve the Activity Selection Problem?",
        "option_a": "Dynamic Programming", "option_b": "Divide and Conquer", "option_c": "Greedy Algorithm", "option_d": "Backtracking",
        "correct_answer": "C", "topic": "GREEDY", "explanation": "The Activity Selection Problem is solved optimally by greedily picking the activity that finishes first.", "order": 19
    },
    {
        "question": "What does a Disjoint Set Union (DSU) or Union-Find data structure primarily keep track of?",
        "option_a": "The shortest path between pairs of vertices", "option_b": "A set of elements partitioned into non-overlapping subsets", "option_c": "The longest increasing subsequence in an array", "option_d": "The frequency of characters in a string",
        "correct_answer": "B", "topic": "GRAPHS", "explanation": "DSU efficiently tracks elements partitioned into disjoint subsets, supporting union and find operations.", "order": 20
    }
]

def run():
    print("Clearing existing questions...")
    PlacementQuestion.objects.all().delete()
    
    print("Injecting new 20 algorithm questions...")
    for q in questions:
        PlacementQuestion.objects.create(**q)
        
    print("Done! Placement test successfully seeded.")

if __name__ == "__main__":
    run()
