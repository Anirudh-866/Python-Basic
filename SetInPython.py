collection={34,556,23,46,45,"anirudh", "kumar", "apnacolege",34,45,556,55}
print(collection) 
print(type(collection))
print(len(collection))

#set ignore the repaeted values and print it only one time
#length of set is unique values in set
null_set=set() # to create null set
print(null_set)
print(type(null_set))
null_set.add(1) #add any element in set.
null_set.add(4)
null_set.add(7)
null_set.add(4)
print(null_set)
null_set.remove(1)
print(null_set)
set1=set()
set1.add(3) 
set1.add("anirudh")
set1.add((1,2,3,4,5)) # to add element in set as a tuple. we don't add dict and list in set .
#set1.clear() # to clear all element of set .

set1.pop() # it pop randomaly values from set.
set1.pop()
print(set1)



set2={2,4,5,6,8,8,6,5,4,6}
set3={45,56,77,35,2,4,5,6,}

print(set2.union(set3)) # to print unique values of two given sets.
print(set2.intersection(set3)) #to print common values in two given sets.