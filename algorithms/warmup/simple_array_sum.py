"""
Problem: https://www.hackerrank.com/challenges/simple-array-sum/problem

Approach: Iterate through the array and accumulate the sum of its elements.

Time Complexity: O(n)
"""

def simpleArraySum(ar):
    total = 0
    for ele in ar:
        total += ele
    return total


if __name__ == '__main__':
    ar_count = int(input().strip())
    ar = list(map(int, input().rstrip().split()))

    result = simpleArraySum(ar)
    print(result)
