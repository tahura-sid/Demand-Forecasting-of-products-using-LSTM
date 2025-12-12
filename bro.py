from cryptography.fernet import Fernet
import base64
import hashlib

encrypted_text = b"gAAAAABnbn8oO0O7Omqtqufcp6Nk5l4484KpgLs6aii8Kz2f_n2XP6Zb3IJfmxOO7iTu_AqYedOy9wpAKVOY5km7sqDJhTdzu2ZBldl8-vwunrvHaL602_ZOsON-koFbo9SUemw4scBmINBESZtjBBPycYIb6uuZ6aWQ70ywnsqYrn8Zyr5Fc2umRkaEghU5JS8eKxU9FA8KSZmMeqweClYM4mm4CyO3nzk7PHwht8usYSpKmNBrQccWCzvGCxFl4T_Q0tTJMk1JIQ_WWhJCcxQMeKMlBJV0oE0AoMd4Aw_o7B3QjTEQorI="

possible_keys = [
    "Lucio",
    "Mr Crypto",
    "Check the pub's records in the book",
    "This was easy. Let's try something harder.",
    "sometimesmachineshavenamesthatyoucantreadsoyouneedabook",
    "SGUgdGVsbHMgeW91ICdTb21ldGltZXMsIG1hY2hpbmU"
]

def generate_keys(phrases):
    """Convert phrases into valid Fernet keys using SHA256 hashing."""
    keys = []
    for phrase in phrases:
        hashed = hashlib.sha256(phrase.encode()).digest()[:32]  # Ensure 32 bytes
        key = base64.urlsafe_b64encode(hashed)  # Convert to Fernet key format
        keys.append(key)
    return keys

valid_keys = generate_keys(possible_keys)

for key in valid_keys:
    try:
        cipher = Fernet(key)
        decrypted_text = cipher.decrypt(encrypted_text)
        print(f"✅ SUCCESS! Key: {key.decode()}\nDecrypted Text: {decrypted_text.decode()}")
        break
    except Exception:
        print(f"❌ FAILED with key: {key.decode()} | Decryption failed.")

print("Exhausted all keys. Try different phrases or brute-force longer keys.")

'''import base64

encoded_key_candidate = "VGhpcyB3YXMgZWFzeS4gTGV0J3MgdHJ5IHNvbWV0aGluZyBoYXJkZXIuIE1yIENyeXB0byBuZWVkcyB5b3VyIGhlbHAgdG8gdW5kZXJzdGFuZCB0aGlzIHRleHQ6IAoKZ0FBQUFBQm5ibjhvTzBPN09tcXRxdWZjcDZOazVsNDQ4NEtwZ0xzNmFpaThLejJmX24yWFA2WmIzSUpmbXhPTzdpVHVfQXFZZWRPeTl3cEFLVk9ZNWttN3NxREpoVGR6dTJaQmxkbDgtdnd1bnJ2SGFMNjAyX1pPc09OLWtvRmJvOVNVZW13NHNjQm1JTkJFU1p0akJCUHljWUliNnV1WjZhV1E3MHl3bnNxWXJuOFp5cjVGYzJ1bVJrYUVnaFU1SlM4ZUt4VTlGQThLU1ptTWVxd2VDbFlNNG1tNEN5TzNuems3UEh3aHQ4dXNZU3BLbU5CclFjY1dDenZHQ3hGbDRUX1EwdFRKTWsxSklRX1dXaEpDY3hRTWVLTWxCSlYwb0UwQW9NZDRBd19vN0IzUWpURVFvckk9CgpIZSB0ZWxscyB5b3UgJ1NvbWV0aW1lcywgbWFjaGluZXMgaGF2ZSBuYW1lcyB0aGF0IGh1bWFucyBjYW4ndCByZWFkIHNvIHlvdSBuZWVkIGEgYm9vayB0byBsb29rIHVwIHRoZWlyIG5hbWVzLiBDaGVjayB0aGUgcHViJ3MgcmVjb3JkcyBpbiB0aGUgYm9vayBhbmQgeW91J2xsIGZpbmQgc29tZXRoaW5nIHRoYXQgbWlnaHQgYmUgdXNlZnVsLic="

decoded_text = base64.b64decode(encoded_key_candidate).decode(errors="ignore")
print(decoded_text)'''

'''import base64

# Given phrase
phrase = "He tells you 'Sometimes, machines have names that humans can't read so you need a book to look up their names. Check the pub's records in the book and you'll find something that might be useful."

# Ensure it's 32 bytes long (by hashing or slicing)
key_bytes = phrase.encode()[:32]  # Take the first 32 bytes

# Base64 encode the key (url-safe)
fernet_key = base64.urlsafe_b64encode(key_bytes)

print("Generated Fernet Key:", fernet_key.decode())'''

