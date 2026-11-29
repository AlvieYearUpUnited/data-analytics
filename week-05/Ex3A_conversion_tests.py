# Alvie Ahmed
# Week 5 Exercise 3.A: Numeric conversion exercises

# ----------------------------------------------------------------------------

# 1. Add a comment to the top using the following format:

# Description: This script tests various numeric
#              conversion techniques
# Author: Alvie Ahmed


# 2. Define the following variables:

a = " 101.1 "      # string variable
b = '55'           # string variable
c = "402 Stevens"  # string variable
d = 'Number 5 '    # string variable 

print (type(a))
print (type(b))
print (type(c))
print (type(d))

# ----------------------------------------------------------------------------
# 3. For each variable above, perform the following transformations, 
#    creating a new variable for each.

a_new = float(a)          
b_new = int(b)        
#c_new = int(c)        # 'ValueError' recieved when cast as int()
#d_new = float(d)      # 'ValueError' recieved when cast as float()

# ----------------------------------------------------------------------------
# 4. Once you have all new variables created (and error-producing lines
#    commented out), print the value of each variable and its type
#    - e.g., print (a, type(a))

print (a_new, type(a_new)) 
print (b_new, type(b_new))
#print (type(c_new))
#print (type(d_new))

# ----------------------------------------------------------------------------
# 5. For each variable, what happens when you try the following? Add comments 
#    to your script to document each result.

# ---
# a) Cast as integer using int()
 
# print (int(a))    #  'ValueError' due to decimal point
print (int(b))      #  55
#print (int(c)) # 'ValueError' due to containing letters 
#print (int(d)) # 'ValueError' due to containing letters 

# ---
# b) Cast as float using float()

print(float(a))  #  101.1
print(float(b))  #  55.0
#print(float(c)) # 'Value error' due to containing letter
#print(float(d)) # 'Value error' due to containing letter

# ---
# c) For variable a, try casting into a float then integer, 
#    like this: int(float(a))

print(int(float(a)))

#    int(float(a)) outputs '101'. It is being initially casted as a float(),
#    then casted as int() afterwards, giving us a valid output 

# ---
# d) Use slicing to add just the numeric portion of the string to a new variable
#    (remember, indexing always starts with 0!), and cast the number as an integer or
#    string, whichever is appropriate

c_num = int(c[:3])
d_num = int(d[7:8])

print(c_num, type(c_num))
print(d_num, type(d_num))

# ---
# e) Use .strip() to remove leading and trailing spaces

print(a.strip())
print(d.strip())

