'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find the smallest number in a array
> Problem link:
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def smallest(arr):
    n = len(arr)
    smallest = float("inf")
    for i in range(0, n):
        smallest = min(smallest, arr[i])
        # if arr[i] < smallest:
        #    smallest = arr[i]
    return smallest
print(smallest(arr))