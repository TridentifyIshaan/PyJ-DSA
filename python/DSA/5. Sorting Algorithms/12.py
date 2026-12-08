'''
> Date Created: 08/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To do merge sort on an array when l(lowest position of array) & r(highest position of array) are given
> Problem link:
    -  https://www.geeksforgeeks.org/problems/merge-sort/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [3, 1, 2, 4, 1, 5, 2, 6, 4]
class Solution:
    def mergeSort(self, arr, l, r):
        def merge(left, right):
            result = []
            i, j = 0, 0
            n, m = len(left), len(right)
            while i < n and j < m:
                if left[i] <= right[j]:
                    result.append(left[i])
                    i+=1
                else:
                    result.append(right[j])
                    j+=1
            while i<n:
                result.append(left[i])
                i+=1
            while j<m:
                result.append(right[j])
                j+=1
            return result
        
        if l >= r: # base case
            return
        mid = (l+r)//2
        self.mergeSort(arr, l, mid)
        self.mergeSort(arr, mid+1, r)
        arr[l:r+1] = merge(arr[l:mid+1], arr[mid+1:r+1])
Solution().mergeSort(arr, 0, len(arr) - 1)
print(arr)