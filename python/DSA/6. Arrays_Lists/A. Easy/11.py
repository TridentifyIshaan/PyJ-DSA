'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To remove duplicates from a sorted array and return array of unique numbers
> Problem link:
    - https://www.geeksforgeeks.org/problems/remove-duplicate-elements-from-sorted-array/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
def removeDuplicates(arr):
    n = len(arr)
    if n<=1:
        return arr
    i = 0
    for j in range(1,n):
        if arr[i] != arr[j]:
            i+=1
            arr[i],arr[j] = arr[j],arr[i]
    return arr[0:i+1] # 0 to i+1
print(removeDuplicates(arr))