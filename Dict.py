dict={
    "name":"anirudh kumar",
    "subject_marks":{
        "maths":78,
        "science":49,
        "evs":30,
    }
}
print(dict)
print(dict.keys()) #to print key value of a dict or nested dict.
print(list(dict.keys())) #type casting of dict or nested dict in list.
print(len(list(dict.keys()))) #print length of of type casted dict.
print(dict.values()) #print values of dict and it also type cast in list.
print(list(dict.values()))

print(dict.items()) # to create tuple form.
pair=list(dict.items())
print(pair[0]) # access each individualy elemets of list

print(dict.get("name"))
# to update or add new key-value in dict .
dict.update({"city":"kolkate"})
print(dict)
new_dict={"age":19}
dict.update(new_dict)
print(new_dict)