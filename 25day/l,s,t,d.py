print("\n--- LIST Examples ---")
my_list = [10, 20, 30, 40, 50]
print("1. Original list:", my_list)

my_list.append(60)
print("2. After append:", my_list)

my_list.insert(2, 25)
print("3. After insert at index 2:", my_list)

removed = my_list.pop()
print("4. After pop(), removed:", removed, "Remaining:", my_list)

print("5. Slicing (index 1 to 3):", my_list[1:4])


print("\n--- SET Examples ---")
my_set = {1, 2, 3, 4, 5}
print("1. Original set:", my_set)

my_set.add(6)
print("2. After add(6):", my_set)

my_set.remove(3)
print("3. After remove(3):", my_set)

print("4. Is 2 in set?", 2 in my_set)

another_set = {4, 5, 6, 7}
print("5. Union with another set:", my_set.union(another_set))


print("\n--- TUPLE Examples ---")
my_tuple = (100, 200, 300, 400, 500)
print("1. Original tuple:", my_tuple)

print("2. Access index 2:", my_tuple[2])

print("3. Length of tuple:", len(my_tuple))

nested_tuple = (1, 2, (3, 4))
print("4. Nested tuple element:", nested_tuple[2][1])

print("5. Check if 300 is in tuple:", 300 in my_tuple)


print("\n--- DICTIONARY Examples ---")
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print("1. Original dictionary:", my_dict)

my_dict["age"] = 31
print("2. After updating age:", my_dict)

my_dict["country"] = "USA"
print("3. After adding country:", my_dict)

removed_value = my_dict.pop("city")
print("4. After pop('city'), removed:", removed_value, "Remaining:", my_dict)

print("5. Keys in dictionary:", my_dict.keys())