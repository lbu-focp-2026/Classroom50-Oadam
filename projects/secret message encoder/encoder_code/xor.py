import random

class xorcipher:
    def encode(self, message, key):
        encoded = ""

        for character in message:
            new_character = chr(ord(character) ^ key)
            encoded = encoded + new_character

        return encoded, key
