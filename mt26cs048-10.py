print("--- 1. TUPLE OPERATIONS ---")
n = int(input("Enter the number of elements for the tuple: "))
elements = []
for i in range(n):
    val = int(input(f"Enter integer {i + 1}: "))
    elements.append(val)

num_tuple = tuple(elements)
print("Tuple:", num_tuple)
print("Maximum value:", max(num_tuple))
print("Minimum value:", min(num_tuple))

target = int(input("Enter an integer to count and find index: "))
print(f"Count of {target}:", num_tuple.count(target))
if target in num_tuple:
    print(f"First index of {target}:", num_tuple.index(target))
else:
    print(f"{target} is not in the tuple.")


print("\n--- 2. SET OPERATIONS ---")
set_a = {10, 20, 30, 40, 50}
set_b = {40, 50, 60, 70, 80}

print("Set A:", set_a)
print("Set B:", set_b)
print("Union:", set_a | set_b)
print("Intersection:", set_a & set_b)
print("Difference (A - B):", set_a - set_b)
print("Symmetric Difference:", set_a ^ set_b)


print("\n--- 3. DICTIONARY OPERATIONS ---")
employees = {
    101: "Aarav",
    102: "Diya",
    103: "Rohan"
}
print("Initial Directory:", employees)

employees[104] = "Meera"
print("After Adding 104:", employees)

if 102 in employees:
    employees[102] = "Diya Sharma"
print("After Updating 102:", employees)

search_id = 103
print(f"Search EmpId {search_id}:", employees.get(search_id, "Employee not found"))

if 101 in employees:
    removed_name = employees.pop(101)
    print(f"Deleted EmpId 101 ({removed_name})")
print("Final Directory:", employees)
