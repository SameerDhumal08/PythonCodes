
########################################## Arithmetic Error

try:
  print(10 / 0)
except ArithmeticError:
  print("Error in calculation")
except:
  print("Something else went wrong")

########################################### Assertion Error

x = "hello"
try:
  assert x == "goodbye"
except AssertionError:
  print("Error in assert statement")
except:
  print("Something else went wrong")

########################################### Attribute Error

x = "Hello"
try:
  print(x.upper())
except AttributeError:
 print("Oops! Strings do not have a toUpperCase method!")
except:
 print("Something else went wrong")

 ########################################## Exception Error

try:
  x = 1 / 0
except Exception as e:
  print("Something went wrong:", e)

