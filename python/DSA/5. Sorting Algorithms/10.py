'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: Insert a single unsorted element at the end of an otherwise sorted array (arr[n - 1]) into its right position, printing the array state after every shift and final insertion.
> Problem link: https://www.hackerrank.com/challenges/insertionsort1/problem
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [ 2, 4, 6, 8, 3]
def insertionSort1(arr):
    n = len(arr)
    key = arr[n - 1]
    j = n - 2
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        print(*arr)
        j -= 1
    arr[j + 1] = key
    print(*arr)
insertionSort1(arr)
print(arr)