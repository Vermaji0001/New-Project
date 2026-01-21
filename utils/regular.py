from passlib.context import CryptContext


password=CryptContext(schemes=["argon2"])


def hash_password(data:str):
    return password.hash(data)

def verify_passowrd(orginal_password:str,hash_password:str):
    return password.verify(orginal_password,hash_password)