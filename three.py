fp=open('abc.txt', 'a')

print(fp.name)
print(fp.mode)
print(fp.readable())
print(fp.writable())
print(fp.closed)    
fp.close()
print(fp.closed)  # This will print True since the file is closed now.