agechecker=int(input("enter your age: "))
if agechecker < 0:
    print("age cannot be a negative number")
else:
    if agechecker >= 10:
        if agechecker <= 20:
            print("the age is between 10-20 years")
        else:
            print("the age is greater than 20")
    else:
        print("the age is less than 10-20")



    