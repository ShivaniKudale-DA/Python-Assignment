#2. What is the difference between below and Explain using id() .
#a = 10
#b = 10
#and
#a = [10]
#b = [10]

#int
a = 10
b = 10

print("Value of a:", a)
print("Value of b:", b)

print("ID of a:", id(a))
print("ID of b:", id(b))

# List
a = [10]
b = [10]

print("ID of a:", id(a))
print("ID of b:", id(b))

#For a = 10 and b = 10, Python usually assigns the same memory location to both variables, 
# so id(a) and id(b) are the same. For a = [10] and b = [10], Python creates two separate list objects, so id(a) and id(b) are different
