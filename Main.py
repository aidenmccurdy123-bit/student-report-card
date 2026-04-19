# name = input("what is your name? ")
# math = int(input("give the marks you got for Math "))
# science = int(input("give the marks you got for Science"))
# english = int(input("give the marks you got for English"))
# biology = int(input("give the marks you got for Biology"))
# economy = int(input("give the marks you got for Economy"))

# student_report_card = (name, math, science, english, biology, economy)
# list = []
# list.append(student_report_card)
# name, math, science, english, biology, economy = student_report_card

# print("---Student report card---")
# print(f"name: {name}")
# print(f"marks for math: {math}")
# print(f"marks for science: {science}")
# print(f"marks for english: {english}")
# print(f"marks for biology: {biology}")
# print(f"marks for economy: {economy}")

students = []
amount = int(input("how many students?"))

for i in range(amount):
    print(f"Enter details for student {i+1}")
    name = input("what is your name? ")
    math = int(input("give the marks you got for Math "))
    science = int(input("give the marks you got for Science"))
    english = int(input("give the marks you got for English"))
    biology = int(input("give the marks you got for Biology"))
    economy = int(input("give the marks you got for Economy"))

    student_report_card = (name, math, science, english, biology, economy)
    students.append(student_report_card)
print("all student records:")
for i in students:
    name, math, science, english, biology, economy = student_report_card
    print("---Student report card---")
    print(f"name: {name}")
    print(f"marks for math: {math}")
    print(f"marks for science: {science}")
    print(f"marks for english: {english}")
    print(f"marks for biology: {biology}")
    print(f"marks for economy: {economy}")