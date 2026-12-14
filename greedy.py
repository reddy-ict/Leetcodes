def knapsack(val,wt,W,n):
    if n == 0 or W == 0:
        return 0
    accept = 0
    if(wt[n-1] <= W):
        #2 options: reject or accept
        accept = val[n-1] + knapsack(val, wt, W-wt[n-1], n-1)
    reject = knapsack(val, wt, W,n-1)
    return max(accept, reject)

    val=[60, 100, 120]
    wt=[10, 20, 30]
    W=5
    n=len(val)
    print(knapsack(val, wt, W, n))
