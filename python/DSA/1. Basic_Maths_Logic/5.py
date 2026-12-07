'''
> Date Created: 07/12/2026
> Author: Ishaan Rastogi
> Purpose: To check if a number is palindrome or not. Ignore negative sign of numbers.
> Problem Links: https://www.geeksforgeeks.org/problems/palindrome0746/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def isPalindrome(n, result=0):
    n = abs(n)
    num = n # saving so that we can keep the original value also along with the reversed number
    while (num>0):
        id = num%10 # last digit
        result = result * 10 + id # appending last digit first
        num = num//10 # removing last digit
    return result==n
print(isPalindrome(-12321))