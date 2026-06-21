import bcrypt 
from database import get_connection

def register_user(username, password):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            password_bytes = password.encode('utf-8')
            hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

            sql = "INSERT INTO users (username, password_hash) VALUES (%s, %s);"
            cursor.execute(sql,(username, hashed.decode('utf-8')))
            
        connection.commit()
        print(f"User'{username}' registered successfully!")
    except Exception as e:
        print("Registion failed:", e)
    finally:
        connection.close()

def verify_user(username, password):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            sql = "SELECT password_hash FROM users WHERE username = %s;"
            cursor.execute(sql, (username,))
            result = cursor.fetchone()

            if not result:
                print("Authentication Failed: User not found.")
                return False
            
            stored_hash = result[0].encode('utf-8')
            password_bytes = password.encode('utf-8')

            if bcrypt.checkpw(password_bytes, stored_hash):
                print(f"Access Granted! Welcome, {username}.")
                return True
            else:
                print("Authentication Failed: Incorrect password.")
                return False
    except Exception as e:
        print("Error during authentication:", e)
        return False
    finally:
        connection.close()