fruits = ("dragonfruit", "mango", "banana", "melon", "orange")

tasks = ["wake up", "eat breakfast", "study", "exercise", "sleep"]

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)

student = {"name": "Nash", "age": 20, "course": "BSIT"}

print("Tuple:", fruits)
print("List:", tasks)
print("Set:", unique_numbers)
print("Dictionary:", student)

tasks.append("do homework")   
tasks.remove("exercise")    
tasks.sort()                
print("Updated List:", tasks)

try:
    fruits[0] = "pineapple"
except TypeError:
    print("Tuple cannot be changed (immutable)")

unique_numbers.add(6)      
unique_numbers.remove(1)    
print("Updated Set:", unique_numbers)

print("Original List:", numbers)
print("Set (duplicates removed):", set(numbers))


student["grade"] = "99"      
student["age"] = 20        

print("Keys:", student.keys())
print("Values:", student.values())
print("Dictionary:", student)
