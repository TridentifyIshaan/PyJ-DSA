'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find Min and Max in an array
> Problem link:
    - https://www.geeksforgeeks.org/problems/find-minimum-and-maximum-element-in-an-array4428/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def getMinMax(arr):
    n = len(arr)
    Min = arr[0]
    Max = arr[0]
    for i in range(0,n):
        Min = min(Min, arr[i])
        Max = max(Max, arr[i])
        '''
        if arr[i] < Min:
            Min = arr[i]
        if arr[i] > Max:
            Max = arr[i]
        '''
    return Min, Max
print(getMinMax(arr))