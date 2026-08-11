# WAP to take marks of 5 students as input and print the name of the student with highest marks.
# IN: students={"Ram":78,"Ravi":89,"Shivangi":82,"Rudra":85,"Rashi":90}
# Ou: Rashi
# students={"Ram":78,"Ravi":89,"Shivangi":82,"Rudra":85,"Rashi":90}

# students = {}

# for i in range(5):
#     name = input(f"Enter name of student {i + 1}: ")
#     marks = int(input(f"Enter marks for {name}: "))
#     students[name] = marks

# max_marks = float('-inf')
# st_name = ""

# for name, marks in students.items():
#     if max_marks < marks:
#         max_marks = marks
#         st_name = name

# print(f"Student with highest marks is {st_name} and makrs are {marks}")




# WAP to take name of fruits/vegetables as keys and price as input. Find and print minimum priced fruit/vegetable
# in the cart.

# groceries={"apple":50,"orange":35,"cucumber":30,"cabbage":38}

# min = float('inf')
# f_name = ""

# for fruit, price in groceries.items():
#     if price < min:
#         min = price
#         f_name = fruit

# print(f"fruit with minimnum price of {price} is {f_name}")






# WAP to take a list of 7 words as input, arrange the words in a dictionary according to the first character
# present in the word:
# In: ["about","avert","perspective","possible","courage","benign","subtle"]
#Ou: {"a":["about","avert"],"p":["perspective","possible"],"c":["courage"],"b":["benign"],"s":["subtle"]}

# inp = ["about","avert","perspective","possible","courage","benign","subtle"]

# out = {}

# inp1 = []

# for ch in inp:
#     if ch[0] not in inp1:
#         inp1.append(ch[0])

# for ch1 in inp1:
#     out[ch1] = []
#     for ch2 in inp:
#         if ch1 == ch2[0]:
#             out[ch1].append(ch2) 

# print(out)







# WAP to take a list as input and create a dictionary where the key is the length of the word and the 
# value is the list of all words having that length.
# InL ["apple","cat","kiwi","dog","grape"]
# Ou: 
# {
#        3:["cat","dog"],
#        4:["kiwi"],
#        5:["apple","grape"]
# }


# inp = sorted(["apple","cat","kiwi","dog","grape"])
# inp1 = []
# out = {}

# for ch in inp:
#     if len(ch) not in inp1:
#         inp1.append(len(ch))

# inp1.sort()        

# for num in inp1:
#     out[num] = []
#     for ch1 in inp:
#         if num == len(ch1):
#             out[num].append(ch1)

# print(out)




# WAP to take 2 dictionaries as input and merged both based on key to have unique key in the end by adding common keys values from both the dictionaries

#inp

# d1 = {"a":5, "b":2, "c":6}
# d2 = {"c":9, "d":7, "e":4}
# d3 = d2.copy()

# for key1, value1 in d1.items():
#     if key1 in d3:
#         d3[key1] = d3[key1] + value1
#     else:
#         d3[key1] = value1

# print(d3)


# WAP to find the word that occurs the maximum number of times in a paragraph using a dictionary. If multiple
# words have the same highest frequency, print all of them (irrespective of the case sensitivity).
# IN:
#Python is easy and Python is a dynamic language. Python is fun to use and has numerous python frameworks.
#Ou:
# Python --> 4
# Python --> 4