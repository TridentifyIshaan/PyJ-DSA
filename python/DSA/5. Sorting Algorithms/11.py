'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To do merge sort on an array
> Problem link:
    - https://takeuforward.org/practice/dsa/merge-sorting
    - https://leetcode.com/problems/sort-an-array/description/?envType=problem-list-v2&envId=merge-sort
    - https://www.naukri.com/code360/problems/merge-sort_920442?leftPanelTabValue=PROBLEM
    - https://www.codechef.com/learn/course/college-design-analysis-algorithms/CPDAA03/problems/DAA012
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 1, 2, 4, 1, 5, 2, 6, 4]
def merge(l, r):
    result = []
    i, j = 0, 0
    n, m = len(l), len(r)
    while i < n and j < m:
        if l[i] <= r[j]:
            result.append(l[i])
            i+=1
        else:
            result.append(r[j])
            j+=1
    while i<n:
        result.append(l[i])
        i+=1
    while j<m:
        result.append(r[j])
        j+=1
    return result

def merge_sort(arr):
    if len(arr) <= 1: # base case
        return arr
    mid = len(arr)//2
    l_arr = arr[:mid]
    r_arr = arr[mid:]
    l_arr = merge_sort(l_arr)
    r_arr = merge_sort(r_arr)
    return merge(l_arr, r_arr)

print(merge_sort(arr))