l1 = [1, 2]
l2 = [1, 2]
print(id(l1))
print(id(l2))
print('')
l1 = [1, 2]
l2 = l1
print(id(l1))
print(id(l2))
print('')

# tuple: immutable (0, 1) with elements: mut/imm

tuple1 = (0, [1, 2])
print(tuple1)
tuple1[1].append(3)
print(tuple1)
print('')
# set: mutable {1, 2, 3} with elements: imm
set1 = {1, 2, 3}
set1.add(7)
print(set1)
set1.remove(2)
print(set1)
print('')

# dict: mutable {'name': "Giorgo", 'age': 55} with elements: {key: value} key: imm and value: mut/imm
dict1 = {"name": "John", "age": 20}
print(dict1)

dict1["age"] = 21 # Αλλαγή
print(dict1)
dict1["city"] = "Athens" # Προσθήκη
print(dict1)
print('')

# list → Mutable
list1 = [1, 2, 3]
print(list1)
list1.append(4)
print(list1)
list1.remove(3)
print(list1)
print('')

# str → Immutable
str1 = "Today it's miteroulas birthday"
print(str1)
str2 = list(str1)
print(str2)
str2.append('hello')
print(str2)
str2[1] = 'a'
print(str2)
# frozenset → Immutable