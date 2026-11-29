# Alvie Ahmed
# Week 5 Exercise 3.A: Numeric conversion exercises
# Lab 2

# ----------------------------------------------------------------------------

# 2. Define the following contact records:

name_1 = "PRIYA SHARMA"
name_2 = "bob NGUYEN"
name_3 = "LaTonya Williams"
salary_1 = "$82,500"
salary_2 = "$74,000"

# ----------------------------------------------------------------------------

# 3. Use .lower() to convert all three names to lowercase,
#    and print each result.

print(name_1.lower())
print(name_2.lower())
print(name_3.lower())

# ----------------------------------------------------------------------------

# 4. Use .title() to convert all three names to title case,
#    and print each result.

print(name_1.title())
print(name_2.title())
print(name_3.title())

# ----------------------------------------------------------------------------

# 5. Use .replace() to remove the $ from both salary strings,
#    and print each result. Test the data type of each value.

salary_1_new = salary_1.replace('$', '')
salary_2_new = salary_2.replace('$', '')

print(salary_1_new)
print(salary_2_new)

print(type(salary_1_new))
print(type(salary_2_new))

# Remove the commas and convert the strings into integers

# ----------------------------------------------------------------------------

# 6. Chain .replace() and int() together in a single line
#    to produce a usable integer from salary_1.
#    Print the result and confirm its type using type().

salary_1_int = int(salary_1.replace('$', '').replace(',', ''))

print(salary_1_int, type(salary_1_int))