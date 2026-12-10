'''
> Date Created: 11/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To check if an array is sorted even if it is rotated
> Problem Link:
    - https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/description/
    - https://www.codechef.com/practice/course/arrays-intermediate/ARRAYSP04/problems/ARRAYSORTED
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [4, 5, 1, 2, 3]
def check(arr):
    n = len(arr)
    drops = 0
    for i in range(n):
        if arr[i]>arr[(i+1)%n]:
            drops += 1
            if drops > 1:
                return False
    return True
print(check(arr))