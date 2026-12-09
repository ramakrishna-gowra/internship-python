 #Python solutions for all 35 assignments across file handling, exception handling, and combined practical applications.

### Part 1: File Handling

##python
# 1. Create college.txt and write details
with open("college.txt", "w") as f:
    f.write("College: National Institute of Technology\n")
    f.write("Department: Computer Science\n")
    f.write("Year of Study: 2nd Year\n")

# 2. Read a file and display content in lowercase
with open("college.txt", "r") as f:
    print(f.read().lower())

# 3. Create a file with 10 city names and display one by one
cities = [
    "Hyderabad", "Mumbai", "Delhi", "Bengaluru", "Chennai",
    "Kolkata", "Pune", "Jaipur", "Kochi", "Ahmedabad"
]
with open("cities.txt", "w") as f:
    for city in cities:
        f.write(city + "\n")

with open("cities.txt", "r") as f:
    for line in f:
        print(line.strip())

# 4. Count the number of lines in a text file
with open("cities.txt", "r") as f:
    lines = f.readlines()
    print("Total lines:", len(lines))

# 5. Create a file with five numbers and calculate their sum
with open("numbers.txt", "w") as f:
    f.write("10\n25\n30\n15\n20\n")

with open("numbers.txt", "r") as f:
    total = sum(int(line.strip()) for line in f if line.strip())
    print("Sum:", total)

# 6. Display only words starting with 'A' (case-insensitive)
with open("sample.txt", "r") as f:
    words = f.read().split()
    a_words = [w for w in words if w.lower().startswith("a")]
    print("Words starting with A:", a_words)

# 7. Create shopping.txt with 5 items, then append 3 more
initial_items = ["Milk", "Bread", "Eggs", "Rice", "Apples"]
with open("shopping.txt", "w") as f:
    for item in initial_items:
        f.write(item + "\n")

extra_items = ["Coffee", "Sugar", "Butter"]
with open("shopping.txt", "a") as f:
    for item in extra_items:
        f.write(item + "\n")

# 8. Find the smallest number from numbers stored in a text file
with open("numbers.txt", "r") as f:
    nums = [float(line.strip()) for line in f if line.strip()]
    print("Smallest number:", min(nums))

# 9. Count uppercase and lowercase letters in a text file
with open("college.txt", "r") as f:
    text = f.read()
    upper_count = sum(1 for ch in text if ch.isupper())
    lower_count = sum(1 for ch in text if ch.islower())
    print(f"Uppercase: {upper_count}, Lowercase: {lower_count}")

# 10. Search for a student's name and display its line number
target = input("Enter student name to search: ").strip().lower()
found = False
with open("students.txt", "r") as f:
    for line_num, line in enumerate(f, start=1):
        if target in line.lower():
            print(f"Found on line {line_num}: {line.strip()}")
            found = True
if not found:
    print("Student not found.")

# 11. Combine contents of two files into a third file
with open("names1.txt", "w") as f1, open("names2.txt", "w") as f2:
    f1.write("Raju\nAnita\n")
    f2.write("Meena\nArun\n")

with open("names1.txt", "r") as f1, open("names2.txt", "r") as f2, open("combined_names.txt", "w") as out:
    out.write(f1.read() + f2.read())

# 12. Copy only even numbers from one file into another
with open("numbers.txt", "r") as src, open("even_numbers.txt", "w") as dst:
    for line in src:
        if line.strip():
            num = int(line.strip())
            if num % 2 == 0:
                dst.write(f"{num}\n")

# 13. Display names of students who scored more than 60
# Expected format in marks.txt per line: Name,Marks (e.g., Raju,78)
with open("marks.txt", "r") as f:
    for line in f:
        if "," in line:
            name, score = line.strip().split(",")
            if float(score) > 60:
                print(name)

# 14. Replace a specific word in a file and save updated content
old_word = input("Word to replace: ")
new_word = input("New word: ")
with open("sample.txt", "r") as f:
    content = f.read()

updated_content = content.replace(old_word, new_word)
with open("sample.txt", "w") as f:
    f.write(updated_content)

# 15. Read a text file and display words in alphabetical order
with open("sample.txt", "r") as f:
    words = [w.strip(".,!?;:\"'()").lower() for w in f.read().split()]
    for word in sorted(words):
        print(word)


### Part 2: Exception Handling


# 16. Handle division by zero
try:
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))
    print("Result:", a / b)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

# 17. Accept age and handle invalid input using ValueError
try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)
except ValueError:
    print("Error: Please enter a valid integer for age.")

# 18. Access the 10th element of a 5-element list
items = [10, 20, 30, 40, 50]
try:
    print(items[9])
except IndexError:
    print("Error: List index out of range (only 5 elements exist).")

# 19. Calculate square and handle invalid input
try:
    num = float(input("Enter a number: "))
    print("Square:", num ** 2)
except ValueError:
    print("Error: Invalid numeric input.")

# 20. Access a missing dictionary key and handle KeyError
student = {"name": "Raju", "marks": 85}
try:
    print(student["grade"])
except KeyError as e:
    print(f"Error: Key {e} does not exist in the dictionary.")

# 21. Calculator handling invalid numeric input and division by zero
try:
    x = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ").strip()
    y = float(input("Enter second number: "))

    if op == "+":
        print("Result:", x + y)
    elif op == "-":
        print("Result:", x - y)
    elif op == "*":
        print("Result:", x * y)
    elif op == "/":
        print("Result:", x / y)
    else:
        print("Unsupported operator.")
except ValueError:
    print("Error: Please enter valid numbers.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# 22. Convert 5 user-entered values to integers without stopping on errors
converted = []
for i in range(1, 6):
    raw = input(f"Enter value {i}: ")
    try:
        converted.append(int(raw))
    except ValueError:
        print(f"Skipping '{raw}': not a valid integer.")
print("Valid integers:", converted)

# 23. Raise ValueError if username contains numbers
username = input("Enter username: ")
if any(char.isdigit() for char in username):
    raise ValueError("Username must not contain numbers.")
print("Valid username:", username)

# 24. Using try, except, else, and finally
try:
    a = int(input("Enter dividend: "))
    b = int(input("Enter divisor: "))
    result = a / b
except (ValueError, ZeroDivisionError) as err:
    print("Operation failed:", err)
else:
    print("Division successful! Result =", result)
finally:
    print("Execution complete.")

# 25. Custom exception InvalidAgeError
class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))
    if age < 18:
        raise InvalidAgeError("Age must be at least 18.")
    print("Access granted.")
except InvalidAgeError as e:
    print("Custom Error:", e)
except ValueError:
    print("Please enter a valid number.")

# 26. Handle TypeError when summing a list containing invalid types
def sum_numbers(values):
    total = 0
    for item in values:
        try:
            total += item
        except TypeError:
            print(f"Skipping invalid element of type {type(item).__name__}: {item}")
    return total

print("Total:", sum_numbers([10, 20, "thirty", 40, None]))

# 27. Custom exception InsufficientBalanceError for money withdrawal
class InsufficientBalanceError(Exception):
    pass

balance = 5000.0
try:
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        raise InsufficientBalanceError("Withdrawal amount exceeds available balance.")
    balance -= amount
    print(f"Withdrawn: {amount}. Remaining balance: {balance}")
except InsufficientBalanceError as e:
    print("Transaction failed:", e)
except ValueError:
    print("Invalid amount entered.")


### Part 3: Combined Practical Tasks

# 28. Student Attendance Recorder
def record_attendance():
    while True:
        name = input("Student name (or 'done' to finish): ").strip()
        if name.lower() == "done":
            break
        status = input("Status (Present/Absent): ").strip().capitalize()
        if status not in ("Present", "Absent"):
            print("Invalid status. Enter Present or Absent.")
            continue
        with open("attendance.txt", "a") as f:
            f.write(f"{name} - {status}\n")

    print("\n--- Attendance Records ---")
    try:
        with open("attendance.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No attendance records found.")

# record_attendance()


# 29. Daily Task Manager
def task_manager():
    while True:
        choice = input("\n1. Add Task  2. View Tasks  3. Exit: ").strip()
        if choice == "1":
            task = input("Enter task: ").strip()
            with open("tasks.txt", "a") as f:
                f.write(task + "\n")
            print("Task saved.")
        elif choice == "2":
            try:
                with open("tasks.txt", "r") as f:
                    tasks = f.readlines()
                    if not tasks:
                        print("No tasks saved yet.")
                    for idx, t in enumerate(tasks, 1):
                        print(f"{idx}. {t.strip()}")
            except FileNotFoundError:
                print("No tasks file found yet.")
        elif choice == "3":
            break

# task_manager()


# 30. Number Analyzer
def number_analyzer():
    with open("user_numbers.txt", "w") as f:
        while True:
            entry = input("Enter a number (or 'q' to stop): ").strip()
            if entry.lower() == "q":
                break
            try:
                val = float(entry)
                f.write(f"{val}\n")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

    with open("user_numbers.txt", "r") as f:
        nums = [float(line.strip()) for line in f if line.strip()]

    if nums:
        print(f"Largest: {max(nums)}")
        print(f"Smallest: {min(nums)}")
        print(f"Average: {sum(nums) / len(nums):.2f}")
    else:
        print("No valid numbers were recorded.")

# number_analyzer()


# 31. Simple Banking Application
class InsufficientFundsError(Exception):
    pass

def banking_app():
    filename = "account.txt"
    try:
        with open(filename, "r") as f:
            holder, bal_str = f.read().strip().split(",")
            balance = float(bal_str)
    except FileNotFoundError:
        holder = input("Enter account holder name: ").strip()
        balance = 1000.0
        with open(filename, "w") as f:
            f.write(f"{holder},{balance}\n")

    while True:
        print(f"\nAccount: {holder} | Balance: {balance:.2f}")
        action = input("1. Deposit  2. Withdraw  3. Exit: ").strip()
        if action == "3":
            break
        try:
            amt = float(input("Enter amount: "))
            if amt <= 0:
                raise ValueError("Amount must be greater than zero.")
            if action == "1":
                balance += amt
            elif action == "2":
                if amt > balance:
                    raise InsufficientFundsError("Insufficient balance.")
                balance -= amt
            with open(filename, "w") as f:
                f.write(f"{holder},{balance}\n")
        except (ValueError, InsufficientFundsError) as e:
            print("Error:", e)

# banking_app()


# 32. Movie Collection Manager
def movie_manager():
    filename = "movies.txt"
    while True:
        choice = input("\n1. Add Movie  2. View All  3. Search  4. Exit: ").strip()
        if choice == "1":
            title = input("Movie title: ").strip()
            year = input("Release year: ").strip()
            with open(filename, "a") as f:
                f.write(f"{title} ({year})\n")
        elif choice == "2":
            try:
                with open(filename, "r") as f:
                    print(f.read() or "Collection is empty.")
            except FileNotFoundError:
                print("No movies recorded yet.")
        elif choice == "3":
            query = input("Search title: ").strip().lower()
            try:
                with open(filename, "r") as f:
                    matches = [line.strip() for line in f if query in line.lower()]
                    print("\n".join(matches) if matches else "No matching movie found.")
            except FileNotFoundError:
                print("No movies recorded yet.")
        elif choice == "4":
            break

# movie_manager()


# 33. Exam Result Management
def exam_results():
    name = input("Enter student name: ").strip()
    marks = []
    for i in range(1, 4):
        while True:
            try:
                m = float(input(f"Enter marks for subject {i} (0-100): "))
                if not (0 <= m <= 100):
                    raise ValueError("Marks must be between 0 and 100.")
                marks.append(m)
                break
            except ValueError as e:
                print("Invalid marks:", e)

    total = sum(marks)
    avg = total / 3
    record = f"{name} | Marks: {marks} | Total: {total:.1f} | Average: {avg:.2f}\n"
    with open("exam_results.txt", "a") as f:
        f.write(record)
    print("Saved:", record.strip())

# exam_results()


# 34. Password Storage Application
class WeakPasswordError(Exception):
    pass

def password_storage():
    try:
        username = input("Enter username: ").strip()
        if not username:
            raise ValueError("Username cannot be empty.")
        password = input("Enter password (min 8 characters): ")
        if len(password) < 8:
            raise WeakPasswordError("Password must be at least 8 characters long.")
        with open("credentials.txt", "a") as f:
            f.write(f"{username}:{password}\n")
        print("Credentials stored successfully.")
    except (ValueError, WeakPasswordError) as e:
        print("Registration failed:", e)

# password_storage()


# 35. Simple Billing System
def billing_system():
    items = []
    while True:
        product = input("Product name (or 'done' to generate bill): ").strip()
        if product.lower() == "done":
            break
        try:
            qty = int(input("Quantity: "))
            price = float(input("Unit price: "))
            if qty <= 0 or price < 0:
                raise ValueError("Quantity must be positive and price non-negative.")
            items.append((product, qty, price, qty * price))
        except ValueError as e:
            print("Invalid entry:", e)

    if not items:
        print("No items billed.")
        return

    grand_total = sum(item[3] for item in items)
    with open("bill.txt", "w") as f:
        f.write("========= INVOICE =========\n")
        for prod, qty, price, subtotal in items:
            f.write(f"{prod:15} x{qty:<4} @ {price:>7.2f} = {subtotal:>8.2f}\n")
        f.write("===========================\n")
        f.write(f"Grand Total: {grand_total:.2f}\n")

    with open("bill.txt", "r") as f:
        print("\n" + f.read())
