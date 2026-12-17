num=[10,40,20,50,30]
print("Original list :" ,num)

num.insert(2,99)
print("After  insert :",num)

num.remove(50)
print("After deletion :",num)
num.reverse()
print("Reversed :",num)

names=("Rahul","Divya","Arjun","Rahul","Seena")
print("Tuple of names:",names)
print("Total names :",len(names))
print("Count of 'Rahul':",names.count("Rahul"))
print("Index of 'Arjun':",names.index("Arjun"))

students={"4MT24ECOO1" :"Rahul","4MT25EC015":"Geetha"}
print("Initial dictionary:",students)
students["MT26CS017"]='Arjun'
print("After adding :",students)
students["4MT24ECOO1"]="Rahul kumar"
print("After updating :",students)
del students["4MT25EC015"]
print("After deleting :",students)
print("All USNs (keys) :",list(students.keys()))
print("All Names (values):",list(students.values()))

def display_list(my_list):
    print("Print list contents:")
    for item in my_list:
        print(" ",item)
def display_tuple(my_tuple):
    print("Tuple contents :")
    for item in my_tuple:
        print(" ",item)
def display_dict(my_dict):
    print("Dictionary contents :")
    for key,value in my_dict.items():
        print(" ",key,"->",value)
display_list([1,2,3])
display_tuple(("red","green","blue"))
display_dict({"a":1 ,"b":2})