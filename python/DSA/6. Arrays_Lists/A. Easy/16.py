'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To left rotate array by one
> Problem link:
    - https://www.naukri.com/code360/problems/left-rotate-an-array-by-one_5026278
    - https://takeuforward.org/practice/dsa/left-rotate-array-by-one
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, -2, 3, 9, 0, 6, 10, 7]
def leftRotate(arr):
    n = len(arr)
    temp = arr[0]
    for i in range(0,n-1):
        arr[i] = arr[i+1]
    arr[n-1]=temp
    return arr
print(leftRotate(arr))