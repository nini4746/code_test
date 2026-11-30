import sys

for line in sys.stdin:
    n = int(line)

    dp = []

    s = "-"
    dp.append(s)

    for x in range(1, n + 1):
        s = dp[x - 1] + " " * len(dp[x - 1]) + dp[x - 1]
        dp.append(s)

    print(dp[n])






"""
input:
0
1
2
3

output:
-
- -
- -   - -
- -   - -         - -   - -
"""
