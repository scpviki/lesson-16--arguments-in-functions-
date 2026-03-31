def factorial(number):
    """this is recursion function"""
    if number==0 or number==1:
        return 1
    else:
        return number*factorial(number-1)
    


print(factorial.__doc__)
print(factorial(0))
print(factorial(5))
print(factorial(9))