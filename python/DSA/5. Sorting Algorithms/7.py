'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To count number of swaps in bubble sort and print first and last element of sorted array
> Problem link: https://www.hackerrank.com/challenges/ctci-bubble-sort/problem
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

a = [ 5, 7, 8, 4, 1, 6, 9, 2]

def countSwaps(a):
    n = len(a)
    count = 0
    for i in range(n-2, -1, -1): 
        for j in range(0, i+1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                count += 1
    print(f"Array is sorted in {count} swaps.")
    print(f"First Element: {a[0]}")
    print(f"Last Element: {a[-1]}")
countSwaps(a)