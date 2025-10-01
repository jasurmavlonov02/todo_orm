from session import Session
from utils import Response, match_password, hash_password
from db import cur, conn,commit , login_required
from models import User, UserRole, TodoType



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
     

@commit
def register_page(username,password,email = None):
    get_user_by_username_query = '''select * from users where username = %s;'''
    cur.execute(get_user_by_username_query,(username,))
    user_data = cur.fetchone()
    if user_data:
        return Response("You already registered",404)
    
    insert_admin_user_query = '''
        insert into users(username,password,role,email)
        values (%s,%s,%s,%s);
    '''
    user_data = (username,hash_password(password),UserRole.USER.value,email)
    cur.execute(insert_admin_user_query,user_data)
    return Response("User created",201)

   
    
    



def logout_page():
    if session.check_session():
        session.session = None
        return Response("Successfully logged out")
    
    return "You first must login.."




@login_required
@commit
def todo_add(title,user_id):
    insert_todo_query = """
    insert into todos(title,description,todo_type,user_id)
    values (%s,%s,%s,%s);
    """
    
    cur.execute(insert_todo_query,(title,None,TodoType.PERSONAL.value,user_id))
    return Response('Todo created')




def todo_list():
    todo_list_query = '''select * from todos;'''
    cur.execute(todo_list_query)
    todos = cur.fetchall()
    for todo in todos:
        print(todo)
        
        
        
# GET , UPDATE , DELETE