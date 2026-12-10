'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To left rotate array by K places in optimal way without slicing
> Problem Link:
    - https://www.geeksforgeeks.org/problems/rotate-array-by-n-elements-1587115621/1
    - https://www.hackerrank.com/challenges/array-left-rotation/problem
    - https://www.naukri.com/code360/problems/rotate-array_1230543

> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 9, 5, 6, 7, 2, 10, 9]
def leftRotatebyK(arr,k):
    def reverse(l, r):
        while l<r:
            arr[l],arr[r]=arr[r],arr[l]
            l+=1
            r-=1
    n = len(arr)
    k = k%n
    reverse(0,k-1)
    reverse(k,n-1)
    reverse(0,n-1)
    return arr
print(leftRotatebyK(arr,5))