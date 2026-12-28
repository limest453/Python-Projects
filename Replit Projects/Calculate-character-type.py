#capitalize turns the first letter of string to uppercase
a = "greetings"
print(a.capitalize())
#casefold turns all the letters in the string to lowercase
b = "HOW ARE YOU ALL?"
print(b.casefold())
#centre returns the centre string
c = "I am good, how about you?"
print(c.center(165))
print(c.center(165,"*"))
#returns true if all characters in the string is number or letters (alphanumeric)
print(a.isalnum())
#returns true if all characters in the string is letters
print(a.isalpha())
#returns true if all characters in the string is number
print(a.isdigit())
#returns true if all characters in the string if there is white space (\n, \t, \r, \v)
print(c.isspace())
d = "\n"
print(d.isspace())
#changes the lowercase letters to uppercase and vise versa
print(c.swapcase())
#doesn't work
print(c.rstrip())
#format specified values in a string
e = ("class", "my", "second", "home")
print("greetings to {} {} {} {}".format(e[1], e[2], e[3], e[0]))
#single format makes the whole line as {}
f = "Good morning to all!"
print("{}".format(f))
#returns true if all characters in string are upper case
print(b.isupper())
#returns true if the string is a valid identifier (valid identifier's are alpanumeric letters or underscores, without spaces)
print(a.isidentifier())
#returns true if all characters in the string are ASCII
print(b.isascii())
#returns true if the string is a numeric string
g = "45"
print(g.isnumeric())
#returns true if string is printable
print(a.isprintable())
#returns true if it is a decimal string
h = "4"
print(h.isdecimal())
#------------------------------------------------------------------
string = "dUNDun_d un"
upper = 0
lower = 0
for i in string:
  if i.islower():
    lower += 1
  elif(i.isupper()):
    upper += 1
print("The number of lowercase letters are", lower, "the number of uppercase letters are", upper)