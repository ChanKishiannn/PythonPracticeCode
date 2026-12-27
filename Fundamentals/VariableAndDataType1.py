#---------------------------------How to Assigned Variable--------------------------------#
firstName = "Christian "
lastName = "Abuda"

# python can print 2 variable
print(firstName + lastName)
#Result is: Christian Abuda

#---------------------------------Other Example------------------------------------------#
firstName = "Christian "
lastName = "Abuda"

fullName = firstName + "" + lastName

print("Hello " + fullName)
#Result is: Hello Christian Abuda

#------------------------------ Int DataType----------------------------------------------#
age = 20
age += 1

#Int Datatype being added then printed
print(age)
#Result is: 21

#-----------------------To Know the DataType of the variable-----------------------------!
age = 20;
age += 1;

print(type(age))

#Result is: <class 'int'> ---> it show that it is DataType Int

#---------------------------Float DataType -----------------------------------------------!
height = 250.5

print(height)
print(type(height))

#Result is: 
#250.5
#<class 'float'>

#-------------------Multiple Assignment--------------------------------------#

name, age, employeed, = "Christian", 23, True

print(name)
print(age)
print(employeed)

#Result is:
#Christian
#23
#True

#-------------------Multiple Assignment Example 2--------------------------------------#

Francis = ErwinJohn = Mikee = JackJack = 30
#if the variable have same value it can minimize the code by follow the syntax above


print(Francis)
print(ErwinJohn)
print(Mikee)
print(JackJack)

#Result is:
#30
#30
#30
#30
