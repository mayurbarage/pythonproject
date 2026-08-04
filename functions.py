# WAF frequent_char() which takes string as parameter and returns the character which is most frequent in the string. If there are multiple characters with the same frequency, return the one which appears first in the string.
# def frequent_char(s):
#     char_count = {}
#     max_count = 0
#     most_frequent_char = None

#     for char in s:
#         char_count[char] = char_count.get(char, 0) + 1
#         if char_count[char] > max_count:
#             max_count = char_count[char]
#             most_frequent_char = char

#     return most_frequent_char

# print(frequent_char("mississippi"))  # Output: 'l'


# WAF unique_char() which takes string as parameter and returns a string with unique characters in the order they appear in the input string.
# def unique_char(s):
#     out = ""
#     for char in s:
#         if char not in out:
#             out = out + char
#     return out

# print(unique_char("appreciate"))  # Output: 'misp'



# WAF to find count_distinct_prime_factors(n) that returns the count of distinct prime factors of a given number n.

# def count_distinct_prime_factors(n):
#     distinct_primes = set()
#     # Check for number of 2s that divide n
#     while n % 2 == 0:
#         distinct_primes.add(2)
#         n //= 2
#     # n must be odd at this point, so we can skip even numbers
#     for i in range(3, int(n**0.5) + 1, 2):
#         while n % i == 0:
#             distinct_primes.add(i)
#             n //= i
#     # This condition is to check if n is a prime number greater than 2
#     if n > 2:
#         distinct_primes.add(n)
#     return len(distinct_primes)

# print(count_distinct_prime_factors(60))  # Output: 3 (2, 3, 5)


#WAF nextprime(n) that returns the next prime number greater than n.

# def nextprime(n):
#     num = num + 1
#     while True:
#         is_prime = True
#         for i in range(2, int(num**0.5) + 1):
#             if num % i == 0:
#                 is_prime = False
#                 break
#         if is_prime:
#             return num
#         num = num + 1
# print(nextprime(14))  # Output: 11

# WAF pivot_min_max_lists(l, x) that takes a list l and a number x as parameters and returns two lists: one containing all elements less than x and the other containing all elements greater than x.

# def pivot_min_max_lists(l, x):
#     if not l:
#         return [], []
#     min_list = []
#     max_list = []
#     for num in l:
#         if num < x:
#             min_list.append(num)
#         elif num > x:
#             max_list.append(num)
    
#     return min_list, max_list

# print(pivot_min_max_lists([5, 2, 9, 1, 5, 6, 3, 8], 4))  


# WAF count_vowels(sentence) that takes a string sentence as parameter and returns a dictionary containing the each word present in the sentence 
# as key and the count of vowels in that word as value.


# def count_vowels(sentence):
#     vowels = "aeiouAEIOU"
#     word_dict = {}
#     words = []
#     current_word = ""

#     for char in sentence:
#         if char == " ":
#             if current_word:
#                 words.append(current_word)
#                 current_word = ""
#         else:
#             current_word = current_word + char

#     if current_word:
#         words.append(current_word)

#     for word in words:
#         count = 0
#         for char in word:
#             if char in vowels:
#                 count += 1
#         word_dict[word] = count

#     return word_dict

# print(count_vowels("Python is powerful programming language"))  # Output: {'Python': 1, 'is': 1, 'powerful': 3, 'programming': 3, 'language': 3}