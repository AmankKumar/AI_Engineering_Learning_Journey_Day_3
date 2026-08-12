# numbers = {1, 2, 3, 4, 5}
#set is unorder collection of unique elements
# print(numbers)
# for i, value in  enumerate(numbers):
#     print(value, i)



# find_user={
#     "aman",
#     "rohan",
#     "sohan",
#     "mohan"
# }

# if "aman" in find_user:
#     print("user is exits")

# aman_skills = {"Python", "Java", "SQL", "Git"}
#intersection
# rohan_skills = {"Python", "JavaScript", "SQL", "React"}
# something_same  = aman_skills & rohan_skills
# print(something_same)



# union
# aman_skills = {"Python", "Java", "SQL", "Git"}

# rohan_skills = {"Python", "JavaScript", "SQL", "React"}
# print(aman_skills | rohan_skills)

# Difference
# A - B
# aman_skills = {"Python", "Java", "SQL", "Git"}

# rohan_skills = {"Python", "JavaScript", "SQL", "React"}
# print(aman_skills - rohan_skills)

# Membership
# 3 in s

# t ={1, 2, 3, 4, 5}

# if 3 in t:
#     print("yes")


# Symmetric difference
# A ^ B

# aman_skills = {"Python", "Java", "SQL", "Git"}

# rohan_skills = {"Python", "JavaScript", "SQL", "React"}

# print(aman_skills ^ rohan_skills)

# Superset
# A.issuperset(B)

# A = {1, 2, 3, 4, 5, 6}
# B = {1, 2, 3, 4, 5, 6, 7}

# print(A.issubset(B))

# Subset
# A.issubset(B)

# A = {1, 2, 3, 4, 5, 6}
# B = {1, 2, 3, 4, 5, 6, 7}

# print(A.issubset(B))

#disjointset A isdisjointset(b)

# A = {1, 2, 3, 4, 5, 6}
# B = {1, 2, 3, 4, 5, 6, 7}

# print(A.isdisjoint(B))

# Length
# A = {1, 2, 3, 4, 5, 6}
# print(len(A))

# Empty set
# s = set(A)
# print(s)

# Add
# A = {1, 2, 3, 4, 5, 6}
# A.add(7)
# print(A)


# Add multiple
# A.update([8, 9, 10])
# print(A)

# Remove
# A.remove(3)
# print(A)

# Safe remove
# A.discard(10)
# print(A)


# Comprehensions
#1set

# numbers = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# print({x**2 for x in numbers})

#list
# a = [1, 2, 3, 4, 5]
# print([x*2 for x in a])

#dictionary
# a = {
#     "name": "aman",
#     "number": [1, 2, 3, 4, 5]
# }

# result = {x: x**2 for x in a["number"]}

# print(result)



#function 
# parameters
# def greet():
#     print("hello")

# greet()




# arguments
# def greet(name):
#     print("hello",name)

# greet("Aman")

# positional arguments
# def students(name , age):
#     print(name, age)

# students("aman", 21)



# keyword arguments
# def students(name, age):
#     print("Name", name)
#     print("Age", age)

# students(name = "aman", age = 21)    
# default arguments
# def students(name = "aman"):
#     print("hello", name)



# students()

# def introduce(name, age, city):
#     print(name)
#     print(age)
#     print(city)

# introduce("Aman", 23, "Noida")

# *args
# def add(*args):
#     print(args)
# print(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)    
# **kwargs

# def add(*args):
#     total = 0
#     for i in args:
#         total =+i

#         return total
# print(add(1, 2, 3, 4, 5))

# return values
# def s(a, b, c):
#     sum = a+b+c
#     return sum 

# print(s(1, 2, 3))
# scope
# def test():
#     x = 10
#     print(x)

# test()