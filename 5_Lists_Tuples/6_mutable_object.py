"""
Python has the following mutable objects:
- list
- dict
- set
- Byte array


"""

shopping_list = ["milk", "pasta", "eggs", "spam", "bread", "rice"]

another_list = shopping_list
print(id(shopping_list))
print(id(another_list))

shopping_list += ["cookies"]

print(shopping_list)
print(id(shopping_list))
print(another_list)
print(id(shopping_list))
a=b=c=d=e=f=another_list
b.append("cream")
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(another_list)
print(shopping_list)
