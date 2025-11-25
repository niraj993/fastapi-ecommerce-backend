from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

class PasswordService:
    def __init__(self):
        self.ph = PasswordHasher(
            time_cost=3,
            memory_cost=64 * 1024,  
            parallelism=2,
            hash_len=32,
            salt_len=16
        )


    def hash_password(self, password: str) -> str:
        return self.ph.hash(password)


    def verify_password(self, hashed_password: str, plain_password: str) -> bool:
        try:
            return self.ph.verify(hashed_password, plain_password)
        except VerifyMismatchError:
            return False
