import bcrypt
from models import User

def hash_password(raw_password : str):
    raw_password = raw_password.encode()
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(raw_password,salt).decode()

def match_password(raw_password,encoded_password):
    raw_password = raw_password.encode()
    encoded_password = encoded_password.encode()
    
    return bcrypt.checkpw(raw_password,encoded_password)



    





class Response:
    def __init__(self,message,status_code = 200):
        self.message = message
        self.status_code = status_code
        
    def __str__(self):
        return f'{self.message} - {self.status_code}'
        
        




# 200  get

# 201 post

# 404
