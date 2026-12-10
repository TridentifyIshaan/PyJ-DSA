'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To remove duplicates from a sorted array and return number of unique elements in optimal way
> Problem link:
    - https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/
    - https://takeuforward.org/practice/dsa/remove-duplicates-from-sorted-array
    - https://www.codechef.com/practice/course/arrays-intermediate/ARRAYSP04/problems/REMOVEDUPLIC
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
def removeDuplicates(arr):
    n = len(arr)
    if n<=1:
        return n
    i = 0
    for j in range(1,n):
        if arr[i] != arr[j]:
            i+=1
            arr[i],arr[j] = arr[j],arr[i]
    return i+1
print(removeDuplicates(arr))