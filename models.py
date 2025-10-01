from enum import Enum
from datetime import datetime


class UserRole(Enum):
    USER = 'user'
    ADMIN = 'admin'

class TodoType(Enum):
    PERSONAL = 'personal'
    WORK = 'work'



class User:
    def __init__(self,
                 
                 username : str,
                 password : str,
                 user_id : int | None = None,
                 role : UserRole | None = None,
                 email : str | None = None,
                 created_at : datetime | None = None):
        self.id = user_id
        self.username = username
        self.password = password
        self.role = role or UserRole.USER.value
        self.email = email
        self.created_at = created_at or datetime.now()
    
    
    @staticmethod
    def from_tuple(user_data : tuple): # user_data = (2,'jasur','$!@$ad','admin','email','created)
        return User(
            user_id = user_data[0],
            username = user_data[1],
            password = user_data[2],
            role = user_data[3],
            email = user_data[4],
            created_at = user_data[5]
        )




class Todo:
    def __init__(self,
                 title : str,
                 user_id : int ,
                 description : str | None,
                 todo_type : TodoType | None = None,
                 todo_id : int | None = None,
                 created_at : datetime | None = None
                 ):
        self.id = todo_id
        self.title = title
        self.description = description
        self.todo_type =todo_type or TodoType.PERSONAL.value
        self.user_id = user_id
        self.created_at = created_at or datetime.now()
       

    def __str__(self):
        return f"{self.title} - {self.description} - {self.todo_type} - {self.user_id}"
