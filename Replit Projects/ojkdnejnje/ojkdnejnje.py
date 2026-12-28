import csv
with open('new.csv', 'w') as n:
  csv_writer=csv.writer(n)
  header = ("name", "city", "class")
  data1 = (
    ("Ayush", "Ajman", "60"),
    ("Astha", "Ajman", "2G"),
    ("Aahan", "Ajman", "Exelent Elepants")
  )
  csv_writer.writerow(header)
  for row in data1:
    csv_writer.writerow(row)