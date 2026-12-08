'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform bubble sort in ascending order
> Problem links:
    - https://www.geeksforgeeks.org/problems/bubble-sort/1
    - https://takeuforward.org/practice/dsa/bubble-sort
    - https://www.naukri.com/code360/problems/bubble-sort_980524
    - https://www.codechef.com/learn/course/college-design-analysis-algorithms/CPDAA01/problems/DAA006
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

nums = [ 5, 7, 8, 4, 1, 6, 9, 2]

def bubble_sort(nums):
    n = len(nums)
    for i in range(n-2, -1, -1): 
        for j in range(0, i+1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
bubble_sort(nums)
print(nums)