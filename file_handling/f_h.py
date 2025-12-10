# create
# f1=open("file_1.txt","x")#to create a file
# f1=open("file_1.txt","r")# it wil ready to read the txt
# data=f1.read()# read the data
# print(data)


#w
# f1=open("file_1.txt","w")
# f1.write("Hi iam ragul")
# f1.read()

# r+ here it will read first and over write the new value
# f1=open("file_1.txt","r+")
# print(f1.read())
# f1.write("Hi iam damall")


# r+ here it will write first and read the new value the new value
# f1=open("file_1.txt","r+")
# print(f1.tell())
# f1.write("Hi iam sachin")
# print(f1.tell())
# print(f1.read())
# print(f1.tell())

#W+
# f1=open("file_1.txt","w+")
# f1.write("This is python fullstack course")
# f1.write("from bangalore branch")
# f1.seek(0)
# data=f1.read()
# print(data)


#a
# f1=open("file_1.txt","a")
# f1.write("from karnataka")

#a+
f1=open("file_1.txt","a+")
f1.seek(0)
f1.read()
f1.write("from india")
data=f1.read()
print(data)