import csv
with open('IPL_2018.csv') as f:
  data=csv.reader(f)
  data_list=list(data)
print(data_list)
match_runs=[]
for row in data_list[1:]:
  print("Total runs scored by",row[0],"in IPL 2018 are",row[4])
  match_runs.append(int(row[4]))
print("Total run scored by all the players in matches are",sum(match_runs))
sixer = []
for row in data_list[1:]: 
  sixer.append(int(row[12]))
print(sixer)
print(sum(sixer))
high=[]
for row in data_list[1:]:
  print("The highest score by",row[0],"in IPL are",row[5])
  high.append(int(row[5]))
print("The highest score by all the players in matches are",sum(high))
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
with open('new.csv', 'r') as g:
 print(g.read())
with open('file.csv', 'r') as h:
  print(h.read())
with open('file.csv', 'w') as y:
  file1= csv.writer(y)
  data2 = (
    ("HIHIHIHHIHIHIHIHIHIHIHIHIHIHIHIHI", "hihihihihibyebyebyebye"),
    ("hi", "hi & bye")
  )
  for row in data2:
   file1.writerow(row)