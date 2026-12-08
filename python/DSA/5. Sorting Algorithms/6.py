'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To optimize bubble sort in descending order for best case
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

nums = [ 1, 2, 3, 4, 5, 6, 7, 8]

def bubble_sort(nums):
    n = len(nums)
    for i in range(n-2, -1, -1): 
        is_swap = False
        for j in range(0, i+1):
            if nums[j] < nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                is_swap = True
        if is_swap == False:
            break
bubble_sort(nums)
print(nums)