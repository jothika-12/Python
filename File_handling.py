# file=open("eg.txt","r")
# print("filename",file.name)
# print("mode",file.mode)
# print("closed?",file.closed)
# file.close()
# print("closed?",file.closed)

# content=file.read()
# print(content)
# file.close()

# with open("eg.txt","r") as f:
#     content=f.read()
#     print(content)

# for line in file:
#     print(line.strip())
# file.close()

# line=file.readline()
# while line:
#     print(line.strip())
#     line=file.readline()
# file.close()

# content=file.read(10)
# print(content)

# with open("eg.txt","a",encoding="utf-8") as f:
#     f.write(" appended line.\n")

# with open("eg.txt","r",encoding="utf-8") as f:
#     print(f.read())

# try:
#     with open("eg.txt","x")as f:
#         f.write("created using exclusive mode.\n")
# except FileExistsError:
#     print("file already exisit")

# line=["first line","second line","third line"]
# text="\n".join(line)+"\n"
# with open ("eg.txt","w") as f:
#     f.write(text)

# with open("eg.txt","r")as f:
#     print(f.read())

# try:
#     f=open("eg.txt","r")
#     content=f.read()
#     print(content)
# except FileNotFoundError:
#     print("file does not exisit")
# finally:
#     f.close()

# with open("eg.txt","r+") as f:
#     content=f.read()
#     print(content)
#     f.write("\n this is a new line")

with open("eg.txt","w+")as f:
    f.write("hello world")
    f.seek(0)
    content=f.read()
    print(content)