import random

message = input("enter a message to encode: ")

key = random.randint(1, 255)

encoded = ""

for character in message:
    new_character = chr(ord(character) ^ key)
    encoded = encoded + new_character

print("encoded message:", encoded)
print("key:", key)
