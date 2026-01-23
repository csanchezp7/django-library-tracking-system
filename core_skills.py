import random
# rand_list =
rand_list = []
for i in range(1, 20):
    rand_list.append(random.randrange(1,20))

print(rand_list)

# list_comprehension_below_10 =
list_a = [x for x in rand_list if x < 10]
print(list_a)

# list_comprehension_below_10 =

# list_b = [x for x in rand_list if filter(lambda x: x < 10, rand_list)]
list_b = filter(lambda x: x < 10, rand_list)
print(list(list_b))