def add(a,b):
    s=a+b
    return(f"addition of {a} + {b} = {s}")
def subtract(a,b):
    d=a-b
    return(f"difference of {a} - {b} = {d}")
def multiply(a,b):
    m=a*b
    return(f"multiplication of {a} * {b} = {m}")
def divide(a,b):
    if (b==0):
        return (" Cannot divide by zero ")
    else:
        d=a/b
        return(f"division of {a} / {b} = {d}")
while True:
    print("\n==================================")
    print("\n       SIMPLE CALCULATOR          ")
    print("\n==================================")
    print("_ _ _ _ _ _ MENU_ _ _ _ _ _ _ ")
    print(" 1. ADDITION  ")
    print(" 2. SUBTRACTION ")
    print(" 3. MULTIPLICATION ")
    print(" 4. DIVISION ")
    print(" 5. EXIT ")

    chs=int(input(" Enter your choice : "))
    if chs==5:
        print(" Thank you ")
        break

    if chs in [1,2,3,4]:
        a=float(input(" Enter first number : "))
        b=float(input(" Enter second number : "))

        if chs==1:
            print("Result:",add(a,b))
        elif chs==2:
            print("Result:",subtract(a,b))
        elif chs==3:
            print("Result:",multiply(a,b))
        elif chs==4:
            print("Result:",divide(a,b))
    else:
        print(" invalid choice ")
    
        
    