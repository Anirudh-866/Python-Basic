num=int(input("Enter your number "))

if(num<0):
    print("number is negative")
elif(num>0):
    if(num<=10):
        print("number is b/w 1 to 10")
    elif(num>10 and num<=20):
        print("number is less than 20 and greater than 10")
    else:
        print("number is greater than 20")
    

 
