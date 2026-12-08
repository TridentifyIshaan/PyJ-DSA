'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform selection sort in descending order
> Problem links:
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

nums = [ 5, 7, 8, 4, 1, 6, 9, 2]

def selection_sort(nums):
    n = len(nums)
    for i in range(0, n):
        max = i
        for j in range(i+1, n):
            if nums[j] > nums[max]:
                max = j
        nums[i], nums[max] = nums[max], nums[i]
    return nums
print(selection_sort(nums))