"""
Problem: https://www.hackerrank.com/challenges/compare-the-triplets/problem

Approach: Compare corresponding elements and increment Alice's or Bob's score.

Time Complexity: O(n)
"""

def compareTriplets(a, b):
    alice_score = 0
    bob_score = 0

    for idx in range(len(a)):
        if a[idx] > b[idx]:
            alice_score += 1
        elif a[idx] < b[idx]:
            bob_score += 1

    return [alice_score, bob_score]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    a = list(map(int, input().rstrip().split()))

    b = list(map(int, input().rstrip().split()))

    result = compareTriplets(a, b)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()


