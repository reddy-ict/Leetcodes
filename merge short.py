def merge_sort(A,B):
    n1 = len(A)
    n2 = len(B)
    merged = [0]*(n1+n2)
    i,j,k = 0,0,0
    while (i < n1 and j < n2):    
        
        if A[i] < B[j]:
            merged[k] = A[i]
            k=k+1
            i=i+1
        else:
            merged[k] = B[j]
            j=j+1
            k=k+1
        while (i < n1):
            merged[k] = A[i]
            k=k+1
            i=i+1
    while (j < n2):
        merged[k] = B[j]
        k=k+1
        j=j+1
    return merged
