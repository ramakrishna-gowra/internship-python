#Topic-1 Data Types
#1st

print(type(-12))
print(type(0))
print(type(12.0))
print(type("-12"))

#2nd
time_num = 4.75
time_text = "4.75 sec"
print(type(time_num))
print(type(time_text))

#3rd
a = 4 - 3j
print(a.real)
print(a.imag)

#4th

flag = False
print(type(flag))

flag = "False"
print(type(flag))

#Topic -2

#5th
stock = 8
order = 10
print(stock >= order)

#6th

box1 = "5kg"
box2 = "5kg"
print(box1 == box2)

#7th

file_size = "12mb"
limit = "12mb"
print(file_size <= limit)

#8th

task1 = 6
task2 = 9
print(task1 < task2)
print(task2 > task1)

#topic -3
#9th
months = ["may", "january", "march","july"]
print(months)
print(months[2])

#10th
values = [45, 60, 75, 90, 100]
print(values[-2])

#11th
values =[12, 24, 36, 48 , 60]
print(values[1:4])

#12th
cities = ["Hyderabad", "Bangalore", "Delhi", "Mumbai", "Chennai"]
print(len(cities))
print(cities[1:])
#####################################################

#Day -3
#Topic -1
#13th
file = "report.pdf"
print(file[:6])
print(file[7:10])

#14th
a = "weekly"
b = "report"
c = a+ " - " +b
print(c)

#15th
a = "the room is blue"
c = a.replace("blue", "green")
print(a)
print(c)

#16th
a = "cat, dog, cat"
b = a.replace("cat", "bird")
print(b)

#17th
a = "internship"
print(a[-2])
print(len(a))

#Topic-2

#18th

a = ["notes.txt", "report.pdf"]
a.append("photo.png")
print(a)

#19th

names = ["neha", "kiran", "asha"]
names.insert(1, "dev")
print(names)

#20th
days1 = ["Monday", "Tuesday"]
days2 = ["wednesday", "Thursday"]
days1.extend(days2)
print(days1)

#21st

a = ["tea", "coffee", "tea", "juice"]
print(a.index("tea"))
print(a.count("tea"))

#22nd

marks = [72, 58, 86]
marks[1] = 68
print(marks)

#23rd

values = [42, 17, 35, 60]
values.sort()
print(values)
values.reverse()
print(values)

#24th
items = ["milk", "bread", "milk", "eggs"]
items.remove("milk")
print(items)

#25th
cities = ["Delhi", "Pune", "Kochi"]
removed_city = cities.pop(0)
print(removed_city)
print(cities)

#26th
colours = ["red", "blue", "green", "yellow"]
del colours[1:3]
print(colours)


#27th

docs = ["a.txt", "b.txt", "c.txt"]
docs.clear()
print(docs)      
print(len(docs))

#28th

dimensions = (1280, 720)
print(type(dimensions))  
print(dimensions[-1])    
print(len(dimensions))

#29th
numbers = (12, 15, 12, 18)
print(numbers[1:3])       
print(numbers.index(12))  
print(numbers.count(12))

#30

single_day = ("Monday",)
print(single_day)       
print(type(single_day))

#31

coords = (5, 8, 12)
new_coords = (coords[0], 10, coords[2])
print(coords)      
print(new_coords)