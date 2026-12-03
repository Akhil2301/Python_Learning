f=open("File/hello_text",'r')

print("File Name ",f.name)
print("Mode : ",f.mode)
print("Is closed ?",f.closed)

f.close();

print("is Closed ? ", f.closed)