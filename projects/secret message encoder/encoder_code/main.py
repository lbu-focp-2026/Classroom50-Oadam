import argparse
import random
import  json

from ceaser import ceasercipher
from vigenere import vigenerecipher
from xor import xorcipher

with open("config.json", "r") as file:
    config = json.load(file)

parser = argparse.ArgumentParser()
parser.add_argument("cipher", choices=["ceaser", "vigenere", "xor"])
args = parser.parse_args()
message = input("enter a message to encode: ")

if args.cipher == "ceaser":
    cipher = ceasercipher()
    key = random.randint(config["ceaser"]["min_key"], config["ceaser"]["max_key"])
    encoded, key = cipher.encode(message, key)

elif args.cipher == "vigenere":
    cipher = vigenerecipher()
    key = input("enter a key: ")

    result = cipher.encode(message, key)

    if result is None:
        exit()

    encoded, key = result

elif args.cipher == "xor":
    cipher = xorcipher()
    key = random.randint(config["xor"]["min_key"], config["xor"]["max_key"])
    encoded, key = cipher.encode(message, key)





print("encoded message:", encoded)
print("key:", key)