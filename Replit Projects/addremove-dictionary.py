dict = {1:"ONE", 
        2:"TWO", 
        3:"THREE", 
        4:"FOUR", 
        5:"FIVE", 
        6:"SIX", 
        7:"SEVEN", 
        8:"EIGHT", 
        9:"NINE",
        10:"TEN"}
#adds a pair (key and value)
dict["11"] = "ELEVEN"
print(dict)
print("")
#removes the pair with the key you wrote
dict.pop(3)
print(dict)
#removes the last element
dict.popitem()
print("")
print(dict)
#deletes the entire dictionary
dict2 = {1: 'ONE', 2: 'TWO', 4: 'FOUR', 5: 'FIVE', 6: 'SIX', 7: 'SEVEN', 8: 'EIGHT', 9: 'NINE', 10: 'TEN', 'difference':'is', 'here':'okay?'}
print("")
print(dict2)
del dict2
print("")
print("NOT POSSIBLE TO PRINT BECAUSE DICTIONARY HAS BEEN DELETED")
print("MAKING COPY OF LIST...COMPLETED")
print("")
#adds an element to the end of the list
dict.update({11:"ELEVEN"})
print(dict)
print("")
#prints only the keys
for i in dict:
  print(i)
print("")
for i in dict.keys():
  print(i)
print("")
#prints all values
for i in dict:
  print(dict[i])
print("")
for i in dict.values():
  print(i)
print("")
#prints all the elements with keys and values
for i in dict.items():
  print(i)
print("")
#copies the original dictionary
dictcopy = dict.copy()
print(dictcopy)
print("")
dict3 = dict.copy()
print(dict3)
x =    {1:"ONE", 
        2:"TWO", 
        3:"THREE", 
        4:"FOUR", 
        5:"FIVE", 
        6:"SIX", 
        7:"SEVEN", 
        8:"EIGHT", 
        9:"NINE",
        10:"TEN"}
dictcopy1 = dict(x)
print(dictcopy1)