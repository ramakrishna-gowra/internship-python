#Part A Dictionares

#Create and Read

#1st 
student = {"name": "Raju", "age": 24, "marks": 85}
print(student["marks"])

#2nd
anita = {"name": "Anita", "marks": 90}
print(anita.get("sectin", "section not assigned"))

#3rd

meena = {"name" : "meena", "age": 21, "marks": 88}
print(meena.keys())
print(meena.values())
print(meena.items())

#4th

arun = {"name": "Arun", "marks":78}
arun["city"] = "hyderabad"
print(arun)

#5th
raju = {"name": "raju"}
raju.setdefault("section", "A")
print(raju)

raju.setdefault("section", "B")
print(raju)

#6th

anita = {"name": "Anita", "marks": 82}
print(anita)
anita["marks"] = 92
print(anita)

#7th
meena = {"name": "meena", "marks": 88}
meena.update({"marks": 95, "section": "B"})
print(meena)

#8th
record = {"name":"Raju", "marks" :85, "section": "A", "city": "hyderabad"}
del record["section"]
print(record)

#9th
record = {"name":"Raju", "marks" :85, "section": "A", "city": "hyderabad"}
removed_marks = record.pop("marks")
print(removed_marks)
print(record)

#10th
record = {"name":"Raju", "marks" :85, "section": "A", "city": "hyderabad"}
last_pair = (record.popitem())
print(last_pair)
print(record)

#11
record = {"name":"Raju", "marks" :85, "section": "A", "city": "hyderabad"}
record.clear()
print(record)
print(len(record))

#12
names = ["raju", "anita","raju", "arun", "anita"]
convert = set(names)
print(len(names))
print(len(convert))

#13
names = set()
names.add("kiran")
names.add("kiran")
print(len(names))

#14

names = {"raju", "anita", "arun"}
print("anita" in names)
print("meena" in names)

#15

names = {"raju","anita"}
names.update(["meena", "john", "raju"])
print(names)
print(len(names))

#16

names = {"raju","anita", "arun"}
names.remove("arun")
names.add("varun")
print(names)

#17

items ={"pen","pencil", "eraser"}
items.remove("eraser")
print(items)

#18

cities = {"delhi","pune", "kochi"}
print(len(cities))
cities.discard("mumbai")
print(len(cities))

#19

file_name = {"notes.txt","report.pdf","photo.png"}
taken_file = file_name.pop()
print(taken_file)
print(file_name)

#20

colors = {"red", "green", "blue"}
colors.clear()
print(len(colors))