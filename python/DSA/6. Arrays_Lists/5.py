'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find the 2nd smallest number in a array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def s_smallest(arr):
    n = len(arr)
    smallest = float("inf")
    s_smallest = float("inf")
    for i in range(0, n):
        smallest = min(smallest, arr[i])
    for j in range(0,n):
        if arr[j] != smallest:
            s_smallest = min(s_smallest, arr[j])
    return s_smallest
print(s_smallest(arr))