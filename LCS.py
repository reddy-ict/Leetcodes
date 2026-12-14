"""def LCS(X, Y):
    m = len(X)
    n = len(Y)
    L = [[0]*(n + 1) for i in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                L[i][j] = 1 + L[i - 1][j - 1]
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])

    return L[m][n]

X = "LONGEST"
Y = "STONE"
print("Length of LCS between X and Y:", LCS(X, Y))"""

def mincoins(coins,n,amount):
 if amount==0:
  return 0
 if amount<0:
  return 9999
 if n<=0 and amount>=1:
  return 9999

 return min(1+mincoins(coins,n,amount-coins[n-1]),
       mincoins(coins,n-1,amount))

coins=[2,3]
amount=7
print (mincoins(coins,len(coins),amount))
