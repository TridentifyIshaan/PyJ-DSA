'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find the 2nd largest number in a array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def s_largest(arr):
    n = len(arr)
    largest = float("-inf") # - infinity
    s_largest = float("-inf")
    for i in range(0, n):
        largest = max(largest, arr[i])
    for j in range(0,n):
        if arr[j] != largest:
            s_largest = max(s_largest, arr[j])
    return s_largest
print(s_largest(arr))