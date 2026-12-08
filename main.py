import mymath
while True:
    print("\n------MYMATH MODULE------")
    print(" 1.Factorial ")
    print(" 2.Check Prime ")
    print(" 3.Reverse Number ")
    print(" 4.Exit ")
    chs=int(input(" Enter your choice : "))

    if (chs==4):
        print(" exist ")
        break
    if chs in[1,2,3]:
        n=int(input(" Enter a number : "))
        if (chs==1):
                print(" Factorial : ", mymath.factorial(n))

        elif (chs==2):
            print("Prime : ",mymath.is_prime(n))
        elif (chs==3):
            print("Reverse : ",mymath.reverse_number(n))
    else:
        print(" Invalid choice ")