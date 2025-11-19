cart = ["apples","bananas","cherries"]
cart.append("donuts")
cart.append("eggs")
cart.append("flour")
print(cart)

cart.remove("cherries")
print(cart)
cart.pop()
print(cart)
cart.pop(0)
print(cart)

cart.append("bananas")
cart.append("grapes")
cart.append("oranges")
print(cart)

fruit=cart[3:]
print(fruit)

count=cart.count("bananas")
print(count)

squares=[]
for i in range(1,10):
    squares.append(i*i)
print(squares)

s2=[i*i for i in range(1,10)]
print(s2)

b_items=[]
for item in cart:
    if item.startswith("b"):
        b_items.append(item)
print(b_items)

b2=[item for item in cart if item.startswith("b")]
print(b2)

inventory = [0] * 10
inventory[0] = 5
inventory[4] = 3

book_genres = {"mystery", "science fiction", "fantasy"}
print(book_genres)
book_genres.add("romance")
print(book_genres)

dups=[1,1,2,3,3,4,4,5,5]
unique=set(dups)
unique=list(unique)
print(unique)

fav_snacks={"kathleen":"tacos","wade":"apples","john":"chips",
            "pat":"chocolate","michelle":"popcorn"}
ks=fav_snacks["kathleen"]
print(ks)

for person in fav_snacks:
    print(person,fav_snacks[person])

for person,snack in fav_snacks.items():
    print(person,snack)

if "Bob" in fav_snacks:
    print(fav_snacks["Bob"])
else:
    fav_snacks["Bob"]='pretzels'
print(fav_snacks)




