f = open('demo.txt','w')
f.write('hello,sai Teja')
f.close()

f = open('demo.txt','r')
data = f.read()
print(data)
f.close()

f = open('demo.txt','a')
f.write("\n welcome to python")
f.close()

with open('demo.txt','r') as f:
    data = f.read()
    print(data)

with open('demo.txt','r') as f:
    data = f.readlines()
    count = len(data)
    print('number of lines:',count)

for i in range(1,101):
    if i >=25 and i <=50:
        print(i)

























































































































