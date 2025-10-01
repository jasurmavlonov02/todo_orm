from session import Session
from utils import Response, match_password
from db import cur, conn
from models import User


session = Session()

def login_page(username : str , password : str):
    user = session.check_session() # None
    
    if user is not None: # user bor 
        return Response('User already logged in.',404)
    
    get_user_by_username_query = '''select * from users where username = %s;'''
    
    cur.execute(get_user_by_username_query,(username,))
    user_data = cur.fetchone()
    
    if user_data is None:
        return Response('User not found.',404)
    
    user = User.from_tuple(user_data)
    
    if not match_password(password,user.password):
        return Response("Password did not match",404)
    
    session.add_session(user)

    return Response("You successfully logged in.",200)
     

def register_page():
    pass


def logout_page():
    if session.check_session():
        session.session = None
        return Response("Successfully logged out")
    
    return "You first must login.."
