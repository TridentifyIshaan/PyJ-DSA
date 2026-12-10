'''
> Date Created: 10/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To remove duplicates from a sorted array and return number of unique elements
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
def removeDuplicates(arr):
    n = len(arr)
    dict = {} # using dictionary for storing unique elements
    for i in range(0,n):
        dict[arr[i]] = 0 # keeping value of keys as 0 because we don't require it
    j = 0
    for k in dict:
        arr[j] = k
        j+=1
    return j
print(removeDuplicates(arr))