my_tuple = (1, 2, 3, "Python", 5.5)
print(my_tuple)

single_tuple = ("Hello",) #Correct way
not_a_tuple = ("'Hello") #Not a Tuple
print(type(single_tuple))
print(type(not_a_tuple))

tuple_from_list = tuple([1, 2, 3])
print(tuple_from_list)

my_tuple = (10, 20, 30, 40, 50)
print(my_tuple[0])
print(my_tuple[-2])
print(my_tuple[len(my_tuple)-1])


print(my_tuple[1:4])
print(my_tuple[:3])
print(my_tuple[3:])
print(my_tuple[::2])
print({f"Reversing a Tuple: {my_tuple[::2]}"})

tuple1 = (1, 2, 3)
tuple2 = ("a", "b", "c")
combined = tuple1 + tuple2
print(combined)


repeated_tuple = ("Hi",) * 100
print(repeated_tuple)

my_tuple = (1, 2, 3)

nested_tuple = (1, 2, [3,4])
print(nested_tuple[2][0])
nested_tuple[2][0] = 99
print(nested_tuple)


