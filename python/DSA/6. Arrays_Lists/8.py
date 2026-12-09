'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To check if an array is sorted or not
> Problem link:
    - https://www.geeksforgeeks.org/problems/check-if-an-array-is-sorted0701/1
    - https://www.hackerearth.com/problem/algorithm/gcd-5/
    - https://www.naukri.com/code360/problems/ninja-and-the-sorted-check_6581957
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def isSorted(arr):
    n = len(arr)
    for i in range(0,n-1):
        if arr[i]>arr[i+1]:
            return False
    return True
print(isSorted(arr))