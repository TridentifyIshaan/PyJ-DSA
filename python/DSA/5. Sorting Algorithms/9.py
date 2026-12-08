'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To do insertion sort in descending order
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [ 3, 5, 6, 4, 8, 9, 10, 7, 1]

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i-1
        while j>= 0 and arr[j]<key:
            arr[j+1] = arr[j]
            j-=1
        arr[j+1] = key
insertion_sort(arr)
print(arr)