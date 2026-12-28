#letter pattern 1
N = int(input("Enter the number of rows"))
ASCII = 65
for i in range (0,N):
  for j in range (0,i+1):
    alphabet = chr(ASCII)
    print(alphabet, end = " ")
    ASCII += 1
  print()
#letter pattern 2
W = int(input("How many letter's do you want? "))
F = int(input("Enter the ASCII code coresponding to the letter you want "))
for i in range (0, W):
  for j in range (0,i+1):
    alphabet1 = chr(F)
    print(alphabet1, end = " ")
  print()
#letter pattern 3
Y = input("Enter the word you want ")
X = ""
for i in Y:
  X += i
  print(X)
#letter pattern 4
G = int(input("Enter the number of rows you want."))
H = 65
M = (2 * G) -2
for i in range (0, G):
  for j in range(0, M):
    print(end = " ")
  M -= 1
  for j in range (0, i+1):
    J = chr(H)
    print(J, end = " ")
    H += 1
  print()
#square pattern
size = int(input("What size do you want? (1 = one letter)"))
count = 0
for i in range(size):
  for j in range(size):
    print(chr(65+count), end = " ")
    count += 1
  print()
#square pattern 2
size1 = int(input("What size do you want? (1 = one letter)"))
for i in range(size1):
  for j in range(size1):
    print(chr(65+i), end = " ")
  print()
#square pattern 3
size2 = int(input("What size do you want? (1 = one letter)"))
for i in range(size2):
  for j in range(65, 65 + size2):
    print(chr(j), end = " ")
  print()
#letter pattern 5
Q = int(input("How many letter's do you want? "))
E = int(input("Enter the ASCII code coresponding to the letter you want "))
for i in range (Q, 0):
  for j in range (Q, i-1,-1):
    alphabet1 = chr(E)
    print(alphabet1, end = " ")
  print()