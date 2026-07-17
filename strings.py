#strings - collection of characters - a-z, A-Z,0-9,(@.$.^)
#PROPERTIES
#1 - Immutable
#2 - Indexed
#3 - ordered

# s="Hello World"
# # print(s[0:5:1])
# print(s[6:11:1])
# print(s[1:10:2])
# print(s[0:10:3])
# print(s[10:5:-1])
# print(s[-7::-1])
# print(s[-1::-1])
# print(s[-1::-2])

#wap to count number of vowels in string
# word=input("Enter a string=")
# cnt_v=0
# for b in word:
#     ch = b.lower()
#     if ch=="a" or ch=="e" or ch=="i" or ch=='o' or ch=="u":
#         cnt_v=cnt_v+1

# print(f"number of vowels in word:{cnt_v}")


#wap to check string is palindrome or not
# str="aabbaa"
# rev_str=str[::-1]
# if str == rev_str:
#     print(f"string is palindrome: {rev_str}")
# else:
#     print("string is not palaindrome")



#wap to take string as input and count the char frequency then write it with its frequency concantenated to each character

# vart=input("Enter input String:")
# char_txt=""
# for ch in vart:
#     if ch not in char_txt:
#         char_txt=char_txt+ch+str(vart.count(ch))

# print(f"Compressed string={char_txt}")


#wap to take string as input and print a new string containing only unique char
#in:achieve Out:achiev

# vart=input("Enter input string: ")
# unique=""
# for ch in vart:
#     if ch not in unique:
#         unique=unique+ch

# print(f"unique string is: {unique}")


#WAP to check two input strings are anagrams or not
#silent <---> listen
# str1=input("Enter first String: ")
# str2=input("Enter second String: ")
# if len(str1)==len(str2):
#     for ch in str1:
#         for ph in str2:
#             if ch in str2 and str1.count(ch) == str2.count(ph):
#                 continue
#             else:
#                 print(f"string is not an anagram string")
#     print(f"string is an anagram string")
# else:
#     print(f"string is not an anagram string")


#another way for anagram
# str1=input("Enter first String: ")
# str2=input("Enter second String: ")
# c=0
# if len(str1)==len(str2):
#     for ch in str1:
#         if ch in str2 and str1.count(ch) == str2.count(ch):
#             c=c+1
#     if c==len(str1):
#         print(f"{str1} and {str2} are anagrams")
#     else:
#         print(f"{str1} and {str2} are not anagrams")
# else:
#     print("Given words are not of same length, hence they can't be anagrams")



#WAP to take a sentence as input and print the longest word present in the string.
# txt=input("Please enter a sentence= ")
# char_cnt=0
# word=max(txt.split())
# print(word)

# same wihout any function
# sentence=input("Please enter a sentence= ")
# word=""
# longest=""
# for ch in sentence:
#     if ch!=" ":
#         word=word+ch
#     else:
#         if len(word)>len(longest):
#             longest=word
#         word=""
# if len(word)>len(longest):
#     longest=word
# print(f"Longest word present in given string is={longest}")    


#WAP to longest word present in the string with unique characters

