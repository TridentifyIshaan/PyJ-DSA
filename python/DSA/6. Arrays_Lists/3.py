'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find the 2nd largest number in a array in most optimal way (single pass)
> Problem link:
    - https://www.geeksforgeeks.org/problems/second-largest3735/1
    - https://takeuforward.org/practice/dsa/second-largest-element
    - https://www.naukri.com/code360/problems/second-largest-element-in-the-array_873375?leftPanelTabValue=PROBLEM
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def s_largest(arr):
    n = len(arr)
    largest = float("-inf") # - infinity
    s_largest = float("-inf")
    for i in range(0, n):
        if arr[i] > largest:
            s_largest = largest
            largest = arr[i]
        elif arr[i] > s_largest and arr[i] != largest:
            s_largest = arr[i]
    return -1 if s_largest == float("-inf") else s_largest
print(s_largest(arr))