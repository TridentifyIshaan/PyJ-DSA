'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To right rotate array by K places in optimal way without slicing
> Problem Link:
    - https://leetcode.com/problems/rotate-array/description/
    - https://www.geeksforgeeks.org/problems/rotate-array-clockwise/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 9, 5, 6, 7, 2, 10, 9]
def rightRotatebyK(arr,k):
    def reverse(l, r):
        while l<r:
            arr[l],arr[r]=arr[r],arr[l]
            l+=1
            r-=1
    n = len(arr)
    k = k%n
    reverse(n-k,n-1)
    reverse(0,n-k-1)
    reverse(0,n-1)
    return arr
print(rightRotatebyK(arr,5))