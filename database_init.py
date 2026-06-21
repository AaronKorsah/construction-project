from database import get_connection

def create_tables():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute (""" 
                CREATE TABLE users ( 
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """);

            cursor.execute ("""
                CREATE TABLE projects (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    project_name VARCHAR(100) NOT NULL,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP      
        )                
    """);

            cursor.execute ( """
                CREATE TABLE project_members (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    project_id INT,
                    role VARCHAR(50),
                    FOREIGN KEY (user_id) REFERENCES (user_id),
                    FOREIGN KEY (project_id) REFERENCES projects(id)       
    )
""");

            cursor.execute ("""
                CREATE TABLE funds (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    project_id INT,
                    user_id INT,
                    amount DECIMAL(10,2) NOT NULL,
                    category VARCHAR(100),
                    description TEXT,
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (project_id) REFERENCES projects(id),
                    FOREIGN KEY (user_id) REFERENCES users(id)       
    )
""");

            cursor.execute ("""
                CREATE TABLE expense (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    project_id INT,
                    user_id INT,
                    amount DECIMAL(10,2) NOT NULL,
                    category VARCHAR(100),
                    description TEXT,
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (project_id) REFERENCES projects(id),
                    FOREIGN KEY (user_id) REFERENCES users(id)         
    )
""");

            cursor.execute ("""
                CREATE TABLE audit_log (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    project_id INT,
                    user_id INT,
                    action VARCHAR(50),
                    amount DECIMAL(10,2),
                    category VARCHAR(100),
                    description TEXT,
                    created_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (project_id) REFERENCES projects(id),
                    FOREIGN KEY (user_id) REFERENCES users(id)       
    )
""");

        connection.commit()
        print("All V2 tables created successfully!")

    finally:
        connection.close()