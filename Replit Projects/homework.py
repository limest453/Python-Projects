colours = {
    "colour1": {
        "clouds": "white",
        "broccoli": "green",
        "cotton": "white"
    },
    "colour2": {
        "wood": "brown",
        "grass": "green",
        "printer_paper": "white"
    },
}
print(colours)
colours2 = colours.copy()
print("")
print(colours2)
print("")
print(colours.get("colour1"))
print("")
print(colours.get("colour2"))
print("")
for i in colours.keys():
    print(i)
print("")
for i in colours.values():
  print(i)
print("")
colours.clear()
print(colours)
del colours
del colours2
