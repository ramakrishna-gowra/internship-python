#TOPICS-OPERATORS AND CONDITIONAL STATEMENTS

#1. Store **72** as a student’s marks and display it. Assign **75** to the same variable and display it again.

marks = 72
print(marks)

marks =75
print(marks)

#2. A student answered **8** questions correctly and earned **4** marks per correct answer. Add **5** bonus marks, subtract a **2**-mark penalty, and display the final score.

score = (8 * 4)+5 - 2
print(score)

#3. There are **23** chocolates, and each packet holds **5**. Use `/`, `//`, and `%` to display how many packets’ worth you have, how many complete packets you can fill, and how many chocolates are left.

chocolates = 23
per_packets = 5

print(chocolates / per_packets)
print(chocolates // per_packets)
print(chocolates % per_packets)

#4. A square has a side length of **6**. Use the power operator to calculate and display its area.

side = 6
area = side ** 2
print(area)

#5. A certificate requires at least **40 marks** and **75% attendance**. Use `and` to check whether a student with **72 marks** and **70% attendance** qualifies. Run it again with **75% attendance**.


marks = 72
attendence = 70

print(marks >= 40 and attendence >= 75)

attendence = 75
print(marks >=40 and attendence >= 75)

#6. A practice session is open to students who score at least **80** on either of two tests. Use `or` to check whether a student who scored **75** and **85** can join.

result1 = 75
result2 = 85

print(result1 >= 80 or result2 >=80)

#7. Store `False` in a variable called `submitted`. Use `not` to display whether the assignment is pending. Change `submitted` to `True` and run it again.

submitted = (False)
print(not submitted)

submitted = (True)
print(not submitted)

#8. A workshop list contains **Raju, Anita, and Arun**. Use `in` to check whether **Anita** is registered.

names = ["Raju", "Anita","Arun"]
print("Anita" in names)

#9. A waiting list contains **Meena** and **John**. Use `not in` to check whether **Varun** is absent from the list.

names = ["Meena", "John"]
print("Varun" not in names)

#10. Create a dictionary with the keys **name**, **age**, and **marks**. Use membership operators to check whether **marks** is a key and whether **section** is absent.

student = {"name": "Raju", "age": 20, "marks": 85}
print("marks" in student)
print("section" not in student)

#11. Use `if` to display **“Distinction”** only when the score is at least **80**. Test your program with **85** and **75**.

score = 85

if score >= 80:
  print("Distinction")

score = 75

if score >= 80:
  print("Distinction")
  

#12. Use `if/else` to display **“Passed”** for a score of at least **40** and **“Failed”** otherwise. Test your program with **39** and **40**.

score = 39

if score >= 40:
  print("Passed")
else:
  print("failed")

score = 40

if score >= 40:
  print("passed")
else:
  print("failed")

#13. A certificate requires at least **40 marks** and **75% attendance**. Use `if/else` and `and` to display **“Eligible”** or **“Not eligible”** for a student with **65 marks** and **74% attendance**. Run it again with **75% attendance**.

marks = 64
attendence = 74

if marks >= 40 and attendence >= 75:
  print("Eligible")
else:
  print("Not Eligible")

marks = 64
attendence = 75

if marks >= 40 and attendence >= 75:
  print("Eligible")
else:
  print("Not eligible")

#  14. A registration list contains **Raju, Ram, and Anita**. Use `if/else` and a membership operator to check for **Meena**. Display **“Registration found”** if she is in the list or **“Registration not found”** otherwise.

names = ["Raju", "Ram", "Anita"]

if "meena" in names:
  print("registration found")

else:
  ("registration not found")

#15. Use `if/elif/else` to display **“Distinction”** for marks of **80 or more**, **“Pass”** for marks from **40 to 79**, and **“Fail”** for marks below **40**. Test **85, 80, 79, 40, and 39**.

for marks in (85, 80, 79, 40, 39):

  if marks >= 80:
    print("Distinction")
  elif marks >= 40:
    print("Pass")
  else:
    print("Fail")

#16. A student scored **38** and received **3** bonus marks. Calculate and display the total. Then display **“Passed”** or **“Failed”** using **40** as the pass mark.

score = (38 + 2)
print(score)

if score >= 40:
  print("Passed")
else:
  print("Failed")

#17. Use a ternary expression to save **“Pass”** or **“Fail”** based on whether the score is at least **40**. Display the result for a score of **65** and run it again with **35**.

score = 65
result = "Pass" if score >= 40 else "Fail"
print(result)

score = 35
result = "Pass" if score >= 40 else "Fail"
print(result)

#18. A list contains **Raju** and **Anita**. Use a ternary expression to save **“Registered”** or **“Not registered”** based on whether **Arun** is in the list. Display the saved result.

students = ["Raju", "Anita"]
status = "Registered" if "Arun" in students else "not registered"
print(status)

#19. A student can join a workshop if they are **18 or older** or have **parental permission**. Use `if/else` and `or` to check whether a **17-year-old** with permission can join. Run it again without permission.

age = 17
for has_permission in (True, False):
    if age >= 18 or has_permission:
        print("Can join")
    else:
        print("Cannot join")

#20. An assignment has a submission status of `False`. Use `if` and `not` to display **“Please submit your assignment”** when it is pending. Change the status to `True` and run it again.

submitted = False
if not submitted:
    print("Please submit your assignment")

submitted = True
if not submitted:
    print("Please submit your assignment")

  



        
          