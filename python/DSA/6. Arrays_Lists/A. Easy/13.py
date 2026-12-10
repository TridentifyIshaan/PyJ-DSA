'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To right rotate array by K places
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 9, 5, 6, 7, 2]
def rightRotatebyK(arr,k):
    n = len(arr)
    r = k%n
    for _ in range(0,r):
        e = arr.pop()
        arr.insert(0,e)
    return arr
print(rightRotatebyK(arr,9))