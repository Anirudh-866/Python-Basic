a=int(input("enter a : "))
g=input("m/f: ")
if((a==1 or a==2)and g=="m"):
    print("fees is 200")
elif((a==3 or a==4)and g=="f"):
    print("fees is 300")
elif(a==5 and g=="m"):
    print("fees is 500")
else:
    print(" no fees")

    