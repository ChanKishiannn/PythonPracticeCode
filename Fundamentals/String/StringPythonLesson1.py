#----------------------------Quotes Inside Quotes----------------------------------------#
#You can use quotes inside a string, as long as they don't match the quotes surrounding the string:
x = 'Hello "Christian Abuda"'
y = "Hello 'Christian Abuda'"

print(x)
print(y)

#Result is:
#Hello "Christian Abuda"
#Hello 'Christian Abuda'

#---------------------------Multiline Strings-----------------------------------------#
#You can assign a multiline string to a variable by using three quotes

a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""

print(a)

#---------------------String are Array-----------------------------------------------#
'''Like many other popular programming languages, strings in Python are arrays of unicode characters.

However, Python does not have a character data type, a single character is simply a string with a length of 1.

Square brackets can be used to access elements of the string.'''

#Example
#Get the character at position 1 (remember that the first character has the position 0):

a = "Hello, World!"
print(a[1])

#Result is: e

#------------------------Looping Through a String--------------------------------------#
#Since strings are arrays, we can loop through the characters in a string, with a for loop.
for x in "banana":
  print(x)
  
#result is:
#b
#a
#n
#a
#n
#a

#-----------------------String Length---------------------------------------------#
#To get the length of a string, use the len() function.
a = "Hello, World!"
print(len(a))

#result is: 13

#-----------------------------Check String-----------------------------------------#
#To check if a certain phrase or character is present in a string, we can use the keyword in.
txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")

#Result is: Yes, 'free' is present.

#-----------------------------Check if NOT-----------------------------------------#
#To check if a certain phrase or character is NOT present in a string, we can use the keyword not in.
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

#Result is: No, 'expensive' is NOT present.
