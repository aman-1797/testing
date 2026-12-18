f=open("py_practise.txt","w")
x = int(input("enter how many words you want to add"))
for i in range (0,x):
    a = input("enter word")
    f.write(a+"\n")

f.close()

#CSV-COMMA SEPARATED VALUE
import csv
with open("sales_data.csv","r")as file:
    data = csv.reader(file)
    for row /

