'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform selection sort in ascending order
> Problem links:
    - https://www.geeksforgeeks.org/problems/selection-sort/1
    - https://takeuforward.org/practice/dsa/selection-sort
    - https://www.naukri.com/code360/problems/selection-sort_981162
    - https://www.codechef.com/learn/course/college-design-analysis-algorithms/CPDAA01/problems/DAA005
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

nums = [ 5, 7, 8, 4, 1, 6, 9, 2]

def selection_sort(nums):
    n = len(nums)
    for i in range(0, n):
        min_index = i
        for j in range(i+1, n):
            if nums[j] < nums[min_index]:
                min_index = j
        nums[i], nums[min_index] = nums[min_index], nums[i]
    return nums
print(selection_sort(nums))