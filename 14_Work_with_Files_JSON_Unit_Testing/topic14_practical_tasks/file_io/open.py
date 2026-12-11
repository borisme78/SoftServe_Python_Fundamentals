#######################################

my_file = open("newfile.txt", 'w')
my_file.write("888999911111111111\nHello SoftServe\n45676fffffffffffffffff")
my_file.write("99999999997777777777777777777777777Hello SoftServe!!!!!\n")
my_file.write("77777788888888833333333333333000000000000")
my_file.close()

# # # # # # # # # # #########################################

my_file = open("newfile.txt", 'a')
my_file.write("\nHello Python and Softserve Academy999999\n")
my_file.close()

#######################################

FILE_NAME = "zen.txt"

try:
    my_file = open(FILE_NAME, encoding = "utf-8")
    # print(my_file)
    for item in my_file:
        print(item, end = "")
except Exception as e:
    print("Error", e)
finally:
    my_file.close()

#######################################

# # mode="x"
# ###########################
try:
    with open("zen_111.txt", "x", encoding="utf-8") as some_file:
        some_file.write("7879874HellonWorld!!!99999")
        some_file.write("\n9634334555555555")
except Exception as e:
    print("Error", e)

########################################

with open("zen_copy.txt",'w', encoding = 'utf-8') as f:
   f.write("1First file\n")
   f.write("2second line\n")
   f.write("3this file contains three lines")

########################################

with open("firstfile13.txt", "x") as file:
    file.write("\nGood byeEEEEEEE8888888888!!!")

#########################################

with open("firstfile2.txt", "a") as new_file:
    print("\nHello, new user2026", file = new_file)

#########################################

try:
    with open("firstfile77.txt", "x") as somefile:
        somefile.write("Hello Python!")
except FileExistsError:
     print("OOPS, File alredy exists")
    
#########################################

with open("firstfile.txt", "r") as my_file:
    print("first call cursor:", my_file.tell())
    str1 = my_file.read(5)
    print("seconds call cursor:", my_file.tell())
    print(str1)

    str2 = my_file.read(7)
    print("third call cursor:", my_file.tell())
    print(str2)
    print(my_file.tell())

########################################

with open("firstfile.txt", "r") as my_file:
    str1 = my_file.readline()
    str2 = my_file.readline()
   
    print(str1)
    print(str2)

#######################################

with open("firstfile1.txt", "r") as my_file:
    str1 = my_file.readlines()
    print(str1)
    print(str1[1])
# # # # # # # # # # # # # # # ##
    print(my_file.tell())
# # # # # # # # # # # # # # #######
    my_file.seek(0) 
    print(my_file.tell())

######################################

import csv
# FILEMY = r'C:/Disks/Desktop18_09_22/NewPythonPresentation/Topic_14/file/csv/c'

with open('email.csv', encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='"')
    for index, row in enumerate(reader, 1):
        if index > 3:
            break
        print(row)

######################################

with open('C:/Disks/Desktop18_09_22/NewPythonPresentation/Topic_14/file/csv/email.csv', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile, delimiter=',', quotechar='"')
    expensive = sorted(reader, key=lambda x: int(x['Identifier']), reverse=True)
    for record in expensive[:10]:
        print(record)

######################################


