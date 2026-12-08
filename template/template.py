"""
Problem: Contains Duplicate
Platform: LeetCode
Link: https://leetcode.com/problems/contains-duplicate/
Topic: Arrays & Hashing
Pattern: Hash Set lookup (O(1) membership check)
Time Complexity: O(n)
Space Complexity: O(n)
Key Insight: Usar set() evita comparar cada elemento com todos os outros.
"""


def contains_duplicate(nums: list[int]) -> bool:
    pass


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False