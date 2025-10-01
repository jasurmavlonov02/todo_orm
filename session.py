from models import User


class Session:
    _instance = None
    
    def __new__(cls,*args,**kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        
        return cls._instance
    
    
    def __init__(self,session : User | None = None):
        self.session = session
        
    def check_session(self):
        return self.session
    
    def add_session(self,user):
        self.session = user
        
    




