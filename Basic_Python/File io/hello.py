# READING A FILE 

f = open('myfile.txt','rb')
#print(f)
text = f.read()
print(text)
f.close()

# WRITING A FILE 

f = open ('myfile2.txt','w')
f.write('Hello World')
f.close()


# Append in file 
f = open ('myfile2.txt','a')
f.write('\nDO you know, I am a sachin')
f.close()

# with ka use karte hai taki hame file close na karni pdhe 
with open('myfile.txt','a') as f:
    f.write("HEY I am inside with")


# METHOD 
# READLINES METHOD   Line by line read karne ke liye use hota hai or ye file myfile.txt me jo likha hai use line by line padhta hai
f = open('myfile.txt','r')
while True:
    line = f.readline()
    if not line:
        break 
    print(line)

# 
f= open('myfile3.txt','r')
i = 0
while True:
    i = i + 1
    line = f.readline()
    if not line :
        break
    m2 = int(line.split(",")[1])
    m3 = int(line.split(",")[2])
    m1 = int(line.split(",")[0])
    print(f"marks of student {i} in Maths is:{m1*2}")
    print(f"marks of student {i} in SST is:{m2*2}")
    print(f"marks of student {i} in English is:{m3*2}")

    print(line)

# WRITELINE METHOD 

f = open ('myfile4.rxt','w')
lines = ['line1','line2','line3']
for line in lines:
    f.write(line + '\n')

f.close()
    




