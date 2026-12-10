'''
> Date Created: 11/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To move zeros to the end of the list in optimal way
> Problem Link:
    - https://leetcode.com/problems/move-zeroes/description/
    - https://www.geeksforgeeks.org/problems/move-all-zeroes-to-end-of-array0751/1
    - https://takeuforward.org/practice/dsa/move-zeros-to-end
    - https://www.naukri.com/code360/problems/interview-shuriken-41-move-zeroes-to-end_240143
    - https://www.codechef.com/practice/course/arrays-intermediate/ARRAYSP04/problems/LASTZERO
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 0, 2, 4, 3, 0, 0, 3, 5, 1]
def moveZeros(arr):
    n = len(arr)
    for i in range(n):
        if arr[i] == 0:
            break
    if n <= 1 or i == n:
        return
    j = i+1
    while j<n:
        if arr[j] != 0:
            arr[i],arr[j] = arr[j],arr[i]
            i+=1
        j+=1
    return arr
print(moveZeros(arr))