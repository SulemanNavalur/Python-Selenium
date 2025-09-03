

num = [1, 2, 3, 4, 5]

snum = map(lambda n : n *2, num)

print(snum)
print(list(snum))

enum =  filter(lambda n : n % 2 == 0, num)
print(enum)
print(list(enum))

enum =  map(lambda n : n % 2 == 0, num)
print(list(enum))