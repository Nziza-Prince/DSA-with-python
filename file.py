with open("data.txt",'w') as f:
    data = "some modified the file data"
    f.write(data)
print(data)
