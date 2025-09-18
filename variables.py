#variables a containers for storing data values
x=5
y="zhans"
print(x)
print(y)

#Variables do not need to be declared with any particular type, and can even change type after they have been set.
x=4   # x is of type int
x="Sally" #x is now of type str
print(x)

#casting-is the process of converting a value from one data type to another.
x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0

#get the type
print(type(x))
print(type(y))

#Single or Double Quotes
x = "John"
# is the same as
x = 'John'

#Case-Sensitive
a = 4
A = "Sally"
#A will not overwrite a

#variable names


myvar = "zhans"
my_var = "zhans"
_my_var = "zhans"
myVar = "zhans"
MYVAR = "zhans"
myvar2 = "zhans"

#error:
#myvar = "zhans"
#y-var = "zhans"
#my var = "zhans"

#Camel Case
myVariableName = "zhans"
#Pascal Case
MyVariablename  = "zhans"
#snake Case
my_variable_name = "zhans"


#Many Values to Multiple Variables
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

x = y = z = "Orange"
print(x)
print(y)
print(z)

#Unpack a Collection
fruits= ["apple", "banana", "orange"]
x, y, z = fruits
print(x)
print(y)
print(z)


#output variables
x = "Python is awesome"
print(x)

x="python"
y = "is"
z = "awesome"
print(x, y, z)
print(x + y + z)
print(x+" "+y+ " "+z)

x = 5
y = 10
print(x + y)

#error
# = 5
# = "John"
#print(x+y)

x = 5
y = "John"
print(x, y)


#global variables

x = "awesome"
def myfunc():
    print("python is " +x)
myfunc()

def myyfunc():
    x = "fantastic"
    print("python is "+x)
myyfunc()
print("python is "+x)

#the global keyword
def myfunc():
    global x
    x = "fantastic"
myfunc()
print("python is " + x)
