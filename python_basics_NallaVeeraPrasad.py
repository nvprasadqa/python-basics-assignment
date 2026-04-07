# Task 1:Creating variables to store person's name, age, height and whether
name = "prasad"
age = 35
height = 6.0
is_Student = False
print("Name:",name, "Age:",age, "Height:",height, "Student:",is_Student)

#Task 2: String Formatting Using the variables from Task 1, print a sentence in the following format: Name: <name> | Age: <age> | Height: <height> | Student: <is_student>
print(f"Name: {name} | Age: {age} | Height: {height} | Student: {is_Student}")

#Task 3: Arithmetic Operations Using the age variable, calculate and print:
age = 35

# Age in months
age_in_months = age * 12

# Age in days (assuming 365 days per year)
age_in_days = age * 365

# Remainder when age is divided by 7
age_remainder = age % 7

# Age raised to the power of 2
age_squared = age ** 2

print(f"Age in months: {age_in_months}")
print(f"Age in days: {age_in_days}")
print(f"Remainder when age is divided by 7: {age_remainder}")
print(f"Age squared: {age_squared}")
