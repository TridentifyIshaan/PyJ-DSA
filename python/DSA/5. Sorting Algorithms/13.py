'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To do quick sort
> Problem link:
    - https://www.geeksforgeeks.org/problems/quick-sort/1
    - https://takeuforward.org/practice/dsa/quick-sorting
    - https://www.naukri.com/code360/problems/quick-sort_983625?leftPanelTabValue=PROBLEM

> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [4, 1, 7, 6, 3, 2, 8]
def partition(arr, l, r):
    pivot = arr[l] 
    i = l
    j = r
    while i < j:
        while i<=r-1 and arr[i] <= pivot:
            i+=1
        while j>=l+1 and arr[j] > pivot:
            j-=1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
    arr[l], arr[j] = arr[j], arr[l]
    return j

def quick_sort(arr, l, r):
    if l < r:
       p_ind = partition(arr, l, r)
       quick_sort(arr, l, p_ind-1)
       quick_sort(arr, p_ind+1, r)
quick_sort(arr,0,len(arr)-1)
print(arr)