x = int(input("Enter any value btw 1 to 100"))

if (x >= 1 and x <= 100) :
    if(x%5 == 0) :
        print("valid number")
    else :
        print("Invalid choice")
else:
    print("invalid number choice")