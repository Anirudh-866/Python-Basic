name="Anirudh"
lines='''this is  a boy
he want a ball
"there is a shop"'''  # for multiple lines of strings we use '''   ''' .
print("My name is ",name)
print("These lines are ",lines)

name1="Kumar"
print(name1[0])
print(name1[1])
print(name1[2])
print(name1[3])
print(name1[4])

print("let's use a for loop/n")
for charater in name:  # to print all charaters of a string we use for loop
    print(charater)

    print(name[0:6])  # for index printing
    print(len(name))  #length of string 
    print(name[-1:len(name)-3])
    print(name[-3:-1]) # 7-3=4 and 7-1=6 so index 4 to 6 here including index 0 to 4 but not index 6.
    nm="harry"
    print(nm[-4:-2])  