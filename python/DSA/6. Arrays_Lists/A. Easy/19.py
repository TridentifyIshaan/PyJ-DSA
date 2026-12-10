'''
> Date Created: 11/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To move zeros to the end of the list
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 0, 2, 4, 3, 0, 0, 3, 5, 1]
def moveZeros(arr):
    n = len(arr)
    temp = []
    for i in range(n):
        if arr[i] != 0:
            temp.append(arr[i])
    m = len(temp)
    for i in range(m):
        arr[i] = temp[i]
    # set others to 0
    for i in range(m, n):
        arr[i] = 0
    return arr
print(moveZeros(arr))