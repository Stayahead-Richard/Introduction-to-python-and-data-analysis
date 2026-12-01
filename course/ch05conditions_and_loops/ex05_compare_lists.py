# 6. Produce a script that writes to stdout a greeting for everyone in the names list who is also in the students list.
'''
names = ['James', 'Fatima', 'Ali', 'Jane', 'Martha', 'David', 'Mohhamed', 'Ann']
students = ['Jane', 'Suleiman', 'David', 'Ali', 'Stuart', 'Hannah', 'Fatima', 'Tom']

for name in names:
    for student in students:
        if name == student:
            print(f"Greetings {name}")
'''
print("\nStudent List")
names = ["James", "Fatima", "Ali", "Jane", "Martha", "David", "Mohammed", "Ann"]
 
students = ["Jane", "Suleiman", "David", "Ali", "Stuart", "Hannah", "Fatima", "Tom"]
 
for name in names:
    for student_name in students:
        if name == student_name:
            print(f"Hello {name}")