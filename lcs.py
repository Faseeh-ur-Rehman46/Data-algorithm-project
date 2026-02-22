# lcs.py
def lcs_ratio(s1, s2):
    """
    Returns normalized LCS ratio between two strings (0-1)
    """
    n, m = len(s1), len(s2)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n):
        for j in range(m):
            if s1[i] == s2[j]:
                dp[i+1][j+1] = dp[i][j]+1
            else:
                dp[i+1][j+1] = max(dp[i][j+1], dp[i+1][j])
    return dp[n][m]/max(n,m) if max(n,m) > 0 else 0