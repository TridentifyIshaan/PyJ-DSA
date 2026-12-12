'''
> Date Created: 12/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find two sum
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, 9, 1, 2, 4, 15, 6, 3]
target = 13
def twoSum(arr, target):
    n = len(arr)
    for i in range(n-1):
        for j in range(i+1,n):
            if arr[i] + arr[j] == target:
                return [i, j]
print(twoSum(arr,target))