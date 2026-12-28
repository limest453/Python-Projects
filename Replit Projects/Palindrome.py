#Sum of 10 natural numbers
sum = 0
for i in range(50, 101):
  sum = sum+i
print("The sum of natural numbers between  50-100 is", sum,"!")
#EVEN ODD EVEN ODD
even = 0
odd = 0
for i in range(11):
  if i %2 == 0:
    even += i
  else:
    odd += i
print("Sum of even numbers is", even)
print("Sum of odd numbers is", odd)
#Multiplication generator
number = int(input("Enter the number of which table you want "))
for i in range(0, 11):
  print("{} x {} = {}".format(number, i, number*i))
#Palindrome
num = input("Enter the number you want: ")
length = len(num)
num = int(num)
reverse = 0
x = num
for i in range(length):
  reminder = num%10 #reminder to find the last digit of the original number
  reverse = reverse*10+reminder
  num = num//10 #removing the last digit from original number
print("The original number is", x)
print("The reverse number is", reverse)
if reverse == x:
  print("Your number is a palindrome number")
else:
  print("Your number is not a palindrome number")
#prime number
numb = int(input("Enter a number to see if it is prime or not: "))
if numb > 2:
  for i in range (int(numb/2)):
    i += 2
    if numb%i == 0:
      print(numb, "is divisible by", i)
      print("hence it is not a prime number!")
      break
    else:
      print(numb, "is only divisible by 1 and", numb)
      print("Hence it is a prime number")
      break