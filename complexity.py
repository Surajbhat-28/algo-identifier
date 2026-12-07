COMPLEXITY_INFO = {
    "Bubble Sort": {
        "time_complexity": {
            "best": "O(n)",
            "average": "O(n^2)",
            "worst": "O(n^2)",
        },
        "space_complexity": "O(1)",
        "explanation": (
            "Bubble Sort repeatedly compares adjacent elements and swaps them if they are "
            "out of order, bubbling the largest values to the end on each pass. With an "
            "early-exit check it runs in O(n) on already-sorted input, O(n^2) otherwise, "
            "and sorts in-place using O(1) extra space."
        ),
    },
    "Selection Sort": {
        "time_complexity": {
            "best": "O(n^2)",
            "average": "O(n^2)",
            "worst": "O(n^2)",
        },
        "space_complexity": "O(1)",
        "explanation": (
            "Selection Sort divides the list into a sorted prefix and an unsorted suffix, "
            "repeatedly scanning the unsorted portion to find the minimum element and swap "
            "it into place. Because it always scans the remaining elements, all cases take "
            "O(n^2) time with O(1) auxiliary space."
        ),
    },
    "Insertion Sort": {
        "time_complexity": {
            "best": "O(n)",
            "average": "O(n^2)",
            "worst": "O(n^2)",
        },
        "space_complexity": "O(1)",
        "explanation": (
            "Insertion Sort builds the sorted array one element at a time by taking each "
            "element and shifting larger sorted elements to the right until it fits. It is "
            "O(n) on nearly or already sorted data, O(n^2) on average/worst cases, and "
            "requires only O(1) extra space."
        ),
    },
    "Merge Sort": {
        "time_complexity": {
            "best": "O(n log n)",
            "average": "O(n log n)",
            "worst": "O(n log n)",
        },
        "space_complexity": "O(n)",
        "explanation": (
            "Merge Sort uses divide-and-conquer to recursively split the array into halves, "
            "sort each half, and merge the two sorted halves back together. It guarantees "
            "O(n log n) time across all cases, at the cost of O(n) auxiliary space for "
            "merging."
        ),
    },
    "Quick Sort": {
        "time_complexity": {
            "best": "O(n log n)",
            "average": "O(n log n)",
            "worst": "O(n^2)",
        },
        "space_complexity": "O(log n)",
        "explanation": (
            "Quick Sort selects a pivot and partitions elements into smaller and larger "
            "groups around it, then recursively sorts the partitions. It averages O(n log n) "
            "time and O(log n) stack space, though poor pivot choices on sorted inputs can "
            "degrade time complexity to O(n^2)."
        ),
    },
    "Linear Search": {
        "time_complexity": {
            "best": "O(1)",
            "average": "O(n)",
            "worst": "O(n)",
        },
        "space_complexity": "O(1)",
        "explanation": (
            "Linear Search inspects elements sequentially from start to end until it finds "
            "the target or reaches the end of the list. It succeeds in O(1) if the target is "
            "first, averages O(n), works on unsorted data, and uses O(1) extra space."
        ),
    },
    "Binary Search": {
        "time_complexity": {
            "best": "O(1)",
            "average": "O(log n)",
            "worst": "O(log n)",
        },
        "space_complexity": "O(1)",
        "explanation": (
            "Binary Search locates a target in a sorted array by repeatedly comparing it "
            "against the middle element and discarding half of the remaining search range. "
            "It finishes in O(1) if the middle matches immediately and O(log n) in average "
            "and worst cases, using O(1) iterative space."
        ),
    },
    "BFS": {
        "time_complexity": {
            "best": "O(V + E)",
            "average": "O(V + E)",
            "worst": "O(V + E)",
        },
        "space_complexity": "O(V)",
        "explanation": (
            "Breadth-First Search (BFS) explores a graph level by level from a starting "
            "vertex using a FIFO queue and a visited set/array. It visits each vertex and "
            "edge at most once in O(V + E) time and stores up to O(V) vertices in the queue "
            "and visited tracker."
        ),
    },
    "DFS": {
        "time_complexity": {
            "best": "O(V + E)",
            "average": "O(V + E)",
            "worst": "O(V + E)",
        },
        "space_complexity": "O(V)",
        "explanation": (
            "Depth-First Search (DFS) explores as far down each branch as possible before "
            "backtracking, using recursion (call stack) or an explicit stack. It runs in "
            "O(V + E) time and requires O(V) space for the visited tracker and recursion or "
            "traversal stack."
        ),
    },
}
