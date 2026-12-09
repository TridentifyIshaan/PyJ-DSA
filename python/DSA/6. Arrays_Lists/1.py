'''
> Date Created: 09/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find the largest number in a array
> Problem link:
    - https://www.geeksforgeeks.org/problems/largest-element-in-array4009/1
    - https://takeuforward.org/practice/dsa/largest-elementen
    - https://www.codechef.com/practice/course/arrays/ARRAYS/problems/UWCOI20A?tab=statement
    - https://www.naukri.com/code360/problems/largest-element-in-the-array-largest-element-in-the-array_5026279?leftPanelTabValue=PROBLEM

> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [55, 32, -97, 99, 3, 67]
def largest(arr):
    n = len(arr)
    largest = float("-inf") # - infinity
    for i in range(0, n):
        largest = max(largest, arr[i])
        # if arr[i] > largest:
        #    largest = arr[i]
    return largest
print(largest(arr))