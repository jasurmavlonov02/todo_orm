import psycopg2
from models import UserRole
import utils


db_info = {
    "database":"abror",
    "user":"postgres",
    "password":"123",
    "host":"localhost",
    "port":"5432"
    
}

conn = psycopg2.connect(**db_info)
cur = conn.cursor()

# decorator



def create_table_users():
    create_table_users_query = """
        create table if not exists users(
            id serial primary key,
            username varchar(155) not null unique,
            password text not null,
            role varchar(15) default 'user',
            email varchar(255) unique,
            created_at timestamptz default current_timestamp
            );
    """
    cur.execute(create_table_users_query)
    conn.commit()
   

def create_table_todos():
    create_table_todos_query = """
        create table if not exists todos(
            id serial primary key,
            title varchar(155) not null,
            description text,
            todo_type varchar(20) default 'personal',
            user_id int references users(id),
            created_at timestamptz default current_timestamp
            );
    """
    cur.execute(create_table_todos_query)
    conn.commit()
   

def add_admin_user():
    insert_admin_user_query = '''
        insert into users(username,password,role,email)
        values (%s,%s,%s,%s);
    '''
    user_data = ('jasur',utils.hash_password('admin123'),UserRole.ADMIN.value,'jasurmavlonov24@gmail.com')
    cur.execute(insert_admin_user_query,user_data)
    conn.commit()




def init():
    create_table_users()
    create_table_todos()
   










