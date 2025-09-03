a=int(input("Enter a number: "))
def fact(n):
    if n<=1:
        return 1
    else:
        return n*fact(n-1)
result=fact(a)
print("The factorial of",a,"is: ",result)