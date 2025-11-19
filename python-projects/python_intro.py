print("hello world!")
# a one line comment

'''
use this for multi line
comments
'''

x = 100
x=5.5
x='hello'
x="hello"
print(x)
x=[1,2,3]
print(x)

x=100
y=10
z=x/y
print(z)
z1=x//y
print(z1)
print(int(z))

min_val=min(x,y)
print(min_val)

raised=2**4
print(raised)
raised=pow(2,4)
print(raised)

x=-1
y=1
if x < 0:
    print("negative")
else:
    print("positive")

if x<0 or y<0:
    print("one is negative")

if x>0 and y>0:
    print("both are negative")

if x==10:
    x=5
elif x==5:
    x=10
else:
    x=15

counter = 0
while counter < 10:
    print(counter)
    counter+=1

a_list=[10,20,30,40,50]
for i in range(5):
    print(i, a_list[i])

for i in range(len(a_list)):
    print(a_list[i], end=" ")

for i in range(len(a_list)-1,-1,-1):
    print(a_list[i])

for i,val in enumerate(a_list):
    print(i,val)

for value in a_list:
    print(value)

def hello_world():
    print("hello world!")
hello_world()

def hello(name):
    print("hello",name)
hello("Bob")

def hello(name="Jack"):
    print("Hello",name)
hello("Alice")
hello()

fname="kathleen"
lname='malone'
flname=fname+" "+lname
print(flname)

fc=flname[0]
lc=flname[-1]
scl=flname[-2]
ftwo=flname[0:2]
lstwo=flname[-2:]