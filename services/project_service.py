from database import get_connection

def create_project(project_name, description, location, created_by):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            sql = """
            INSERT INTO projects
            (project_name, description, location, status, completion_percentage, created_by)
            VALUES (%s, %s, %s, %s, %s, %s);
            """

            cursor.execute(sql, (
                project_name,
                description,
                location,
                "IN_PROGRESS",
                0,
                created_by
            ))

            project_id = cursor.lastrowid

        connection.commit()
        print(f"Project '{project_name}' created successfully!")

        return project_id

    except Exception as e:
        print("Error creating project:", e)
        return

    finally:
        connection.close()


def get_projects():
    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            sql = """SELECT id, project_name, status, completion_percentage FROM projects;"""

            cursor.execute(sql)
            
            projects = cursor.fetchall()

            if not projects:
                print("No projects found.")
                return[]
            print("\n AVAILABLE PROJECTS")
            print("-" * 40)

            for p in projects:
                print(f""" 
ID: {p[0]}
Name: {p[1]}
Status: {p[2]}
Progress: {p[3]}
--------------------------
""" )
                
                return projects
    except Exception as e:
        print("Error fetching projects:", e)
        return []
    finally:
        connection.close()



def get_project(project_id):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            sql = """SELECT id, project_name, status, completion_percentage 
            FROM projects;
            WHERE id = %s;
            """
            cursor.execute(sql, (project_id,))
            projects = cursor.fetchone()

            if not projects:
                print("Project not found.")
                return None
            
                return project
    
    except Exception as e:
        print("Error fetching projects:", e)
        return None
    
    finally:
        connection.close()



