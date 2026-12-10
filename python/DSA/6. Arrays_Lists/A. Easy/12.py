'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To right rotate array by one
> Problem link:
    - https://www.geeksforgeeks.org/problems/cyclically-rotate-an-array-by-one2614/1
    - https://www.naukri.com/code360/problems/cyclically-rotate-an-array-by-one_1112658
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, -2, 3, 9, 0, 6, 10, 7]
def rightRotate(arr):
    n = len(arr)
    temp = arr[n-1]
    for i in range(n-2, -1, -1):
        arr[i+1] = arr[i]
    arr[0]=temp
    return arr
print(rightRotate(arr))