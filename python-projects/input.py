name=input()
print("hello",name)

num=input("Enter a number")
print(num)
num=num*2
print(num)

try:
    num=int(input("Enter a number"))
    print(num)
except:
    print("you did not enter a number")

with open("movies.txt") as file:
    for line in file:
        print(line.strip())

filename=input("Enter a filename")
with open(filename) as file:
    for line in file:
        print(line)

with open("heights.txt") as file:
    for line in file:
        info=line.strip().split()
        print(info)

num=input()
print(f"you entered {int(num)+5}")