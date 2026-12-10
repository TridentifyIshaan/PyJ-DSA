'''
> Date Created: 11/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To do Linear Search
> Problem Link:
    - https://www.geeksforgeeks.org/problems/search-an-element-in-an-array-1587115621/1
    - https://www.codechef.com/learn/course/searching-sorting-new/SRCHSORT01/problems/SESO03
    - https://www.naukri.com/code360/problems/linear-search_6922070
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 0, 2, 4, 3, 0, 0, 3, 5, 1]
def linearSearch(arr, target):
    n = len(arr)
    for i in range(n):
        if arr[i] == target:
            return i
    return -1
print(linearSearch (arr, 3))