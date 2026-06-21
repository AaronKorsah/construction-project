from database import get_connection

def get_project_history(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:

            sql = """
            SELECT 
                id,
                user_id,
                project_id,
                action,
                amount,
                category,
                details,
                created_at
            FROM audit_logs
            WHERE projet_id = %s
            ORDER BY created_at DESC;
            """

            cursor.execute(sql, (project_id,))
            logs = cursor.fetchall()
            #If no logs found
            if not logs:
                print("No activity found for this project.")
                return[]
            
            print("\n PROJECT AUDIT HISTORY")
            print("_" * 50)

            for log in logs:
                print(f""" 
Time: {log[7]}
User ID: {log[1]}
Action: {log[3]}
Amount: {log[4]}
Category: {log[5]}
Details: {log[5]}
----------------------------------------
""")
            return logs
        
    except Exception as e:
        print("Error fetching audit logs:", e)
        return[]
    finally:
        connection.close()

