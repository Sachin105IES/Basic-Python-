# arr = [6,3,4,7,2,1,9]
# n = len(arr)
# for i in range(n):
#     isSwap = False
#     for j in range(n-i-1):
#         if arr[j] > arr[j+1]:
#             temp = arr[j]
#             arr[j] = arr[j+1]
#             arr[j+1] = temp
#             isSwap = True
#     if not isSwap:
#         break
#     print(arr)

def marge(arr,l,mid,r):
    a = []
    b = []
    for i in range(l,mid+1):
        a.append(arr[i])
    for i in range(mid+1,r+1):
        b.append(arr[i])
    
    i,j,k = 0,0,l
    while k<=r:
        if j == len(b):
            arr[k]=a[i]
            i+=1
            k+=1
        elif i == len(a):
            arr[k]=b[j]
            j+=1
            k+=1

        elif a[i]<=b[j]:
            arr[k]=a[i]
            i+=1
            k+=1
        else:
            arr[k]=b[j]
            j+=1
            k+=1

def margeSort(arr,l,r):
    if l>=r:
        return
    mid = (l+r)//2
    margeSort(arr,l,mid)
    margeSort(arr,mid+1,r)
    marge(arr,l,mid,r)

def ArraySort (arr):
    margeSort(arr,0,len(arr)-1)
    return arr 
print(ArraySort([6,3,4,7,2,1,9]))



