# with open('IPL_2018.csv') as f:
#   data=f.readlines()

# print(data)


# import csv

# with open('IPL_2018.csv') as f:
#   data=csv.reader(f)

#   for row in data:
#     print(row)


# import csv

# with open('IPL_2018.csv') as f:
#   data=csv.reader(f, delimiter=',')

#   for row in data:
#     print(row)


import csv

with open('IPL_2018.csv') as f:
  data=csv.reader(f)

  data_list=list(data)

print(data_list)

import csv

with open('IPL_2018.csv') as f:
  data=csv.reader(f)
  data_list=list(data)

match_runs=[]
for row in data_list[1:]:
  print("Total runs scored by",row[0],"in IPL2018 are",row[4])
  match_runs.append(int(row[4]))

print("Total run scored by all the players in matches are",sum(match_runs))


# import csv

# with open('IPL_2018.csv') as f:
#   data=csv.reader(f)
#   data_list=list(data)

# sixers=[]
# for row in data_list[1:]:
#   sixers.append(int(row[12]))

# print(sum(sixers))
# print(sixers)

# with open('IPL_2018.csv') as f:
#   data=csv.reader(f)
#   data_list=list(data)

# wickets=[]
# for row in data_list[1:]:
#   wickets.append(int(row[17]))

# print(sum(wickets))
# print(wickets)



# import csv

# with open('new.csv','w') as f:
#   csv_writer=csv.writer(f)
#   header=('Name','Class','City')
#   data=(
#     ('Akash','6','11'),
#     ('Shishir','9','14'),
#     ('Geeta','11','15')
#   )

#   csv_writer.writerow(header)
#   for row in data:
#     csv_writer.writerow(row)