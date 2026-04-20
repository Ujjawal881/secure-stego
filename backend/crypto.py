from cryptography.fernet import Fernet
import base64
import hashlib

def generate_key(password):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

def encrypt_data(data, password):
    key = generate_key(password)
    cipher = Fernet(key)
    return cipher.encrypt(data)

def decrypt_data(encrypted_data, password):
    key = generate_key(password)
    cipher = Fernet(key)
    return cipher.decrypt(encrypted_data)