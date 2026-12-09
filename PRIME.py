num = int(input("enter a number"))
if num <= 1:
    print("not a prime:")
else:
    for i in range(2,num):
        if num % 1 == 0:
            print("it is not prime")
            break
    else:
        print("prime")