#f = open('data.txt', 'r')
f = open('data.txt', 'r+')
# read the entire file
data = f.readlines()
print(data)

# write to the file
f.write("This is a new line.")

f.close()