'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To right rotate array by K places in optimal way with slicing
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 9, 5, 6, 7, 2, 10, 9]
def rightRotatebyK(arr,k):
    n = len(arr)
    k = k%n
    return (arr[n-k:] + arr[:n-k])
print(rightRotatebyK(arr,5))