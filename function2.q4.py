# In recursion print numbers from one to n.
# in recursion print numbers from n to 1


def Print_numbers(n):
    if n == 0:
        return
        print_numbers(n-1)
        print(n)
        
        
n = int(input("Enter a number" ))
Print_numbers(n)
