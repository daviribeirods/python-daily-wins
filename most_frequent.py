"""
Problem: Contains duplicate in an array of numbers
Plataform: codewars
Link: https://www.codewars.com/kata/56582133c932d8239900002e/solutions/python
Topic: Arrays & Hashing
Pattern: Hash set lookup O(1) memmbership check
Time Complexity: O(n)
Space Complexity: O(n)
Key Insight: Use built-in, optimized Python library Counter from collections
"""

from collections import Counter

def most_frequent_item_count(collection):
    # Do your magic. :)
    if not collection:
        return 0

    count = Counter(collection)

    return max(count.values())
    
if __name__ == '__main__':

    samples = [
        -1, 1, 2, 3, -1, 4, 5, -1
    ]

    output = most_frequent_item_count(samples)

    print(output)