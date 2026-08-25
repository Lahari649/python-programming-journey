print("======================================")
print("           STUDENT REPORT              ")
print("======================================")

name = input("Enter name:")
age = int(input("Enter age:"))
branch = input("Enter branch:")
college = input("Enter college:")

student ={
 "name": name,
 "age":age,
 "branch":branch,
 "college":college
}
 
print("Name:", student["name"])
print("Age:", student["age"])
print("Branch:", student["branch"])
print("College:", student["college"])
print("--------------MARKS--------------------")
python = int(input("Enter Python marks:"))
maths = int(input("Enter Maths marks:"))
english = int(input("Enter English marks:"))
physics = int(input("Enter Physics marks:"))
dsa = int(input("Enter DSA marks:"))

marks ={
    "python" : python,
    "maths" : maths,
    "english" : english,
    "physics" : physics,
    "dsa" : dsa
}

print("Python:", marks["python"])
print("Maths:", marks["maths"])
print("English:", marks["english"])
print("Physics:", marks["physics"])
print("DSA:", marks["dsa"])

total = sum(marks.values())
average = total / len(marks)
highest = max(marks.values())
lowest = min(marks.values())

print("Total", total)
print("Average", average)
print("Highest", highest)
print("Lowest", lowest)

if average >=90:
    print("Excellent")
elif average >=75:
    print("Very Good")
elif average >=50:
    print("Good")
else:
    print("Needs Improvement")

print("======================================")