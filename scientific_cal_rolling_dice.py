#Store 1 sales data
store1 = ["Rice", "Wheat", "Milk", "Sugar", "Oil"]

# Store 2 sales data
store2 = ["Milk", "Sugar", "Tea", "Coffee", "Oil"]

# 1️ Total items count in both stores combined
total_sales = len(store1) + len(store2)
print("Total number of items sold (both stores combined):", total_sales)

# 2 Common items in both stores
common_items = list(set(store1) & set(store2))
print("Common items in both stores:", common_items)

# 3️ Items only in Store 1
only_store1 = list(set(store1) - set(store2))
print("Items only in Store 1:", only_store1)


#TASK2              TASK2               TASK2                   TASK2
from collections import Counter

# Take input from user
word1 = input("Enter first word: ").strip().lower()
word2 = input("Enter second word: ").strip().lower()

# Compare using Counter
if Counter(word1) == Counter(word2):
    print("The words are Anagrams ✅")
else:
    print("The words are NOT Anagrams ❌")


#TASK3                 TASK3                          TASK3                          TASK3
import random
import string

def generate_password(length=10):
    # Ensure at least one uppercase, lowercase and digit
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)

    # Remaining characters
    remaining_length = length - 3
    all_characters = string.ascii_letters + string.digits
    remaining_chars = ''.join(random.choice(all_characters) for _ in range(remaining_length))

    # Combine all characters
    password_list = list(upper + lower + digit + remaining_chars)
    
    # Shuffle to make it random
    random.shuffle(password_list)

    # Convert list to string
    password = ''.join(password_list)
    
    return password

# Generate and print password
print("Generated Password:", generate_password())