#dictionaries is a collection which is ordered not by index but by keys and values
dict = {'ambush':'a suprise attack in planned way',
    'abortive': 'failing to show intended result',
    'caliber':'quality of someone\'s character'}
#print all of the keys and values in dict
print(dict)
#prints how many pair there are in dict
print(len(dict))
#prints what data type dict is in
print(type(dict))
#prints all the keys in dict
print(dict.keys())
#prints all the values in dict
print(dict.values())
#prints the value for ambush in dict
print(dict["ambush"])
#prints the value for abortive in dict
print(dict["abortive"])
#prints the value for caliber in dict
print(dict["caliber"])
#prints the value for ambush in dict
print(dict.get("ambush"))
#prints the value for abortive in dict
print(dict.get("abortive"))
#prints the value for caliber in dict
print(dict.get("caliber"))
#this is the way to change the value of a particular key
dict1 = {1:"ONE", 2:"TWO", 3:"THREE", 4:"SIX"}
print(dict1)
dict1[4] = "FOUR"
print(dict1)
data = {"boolean": "TrueFalseTrueFalse", "int": "12345", "string": "hello", "float": "4.5 6.7 4.3 0.23", "alnum": "23RED", "whitespaces": "\n", "dict": "dict = {}", "list": "list = []", "tuple": "tuple = ()", "ceil": ""}
print(data.get("boolean"))
print(data["string"])
print(data)
data["float"] = "3.4 5.6 7.8 0.98 2.31"
print(data)
print(data.values())