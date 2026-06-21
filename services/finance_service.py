from database import get_connection

def add_funds(user_id, project_id, amount, source, description=""):
    connection = get_connection

    try:
        with connection.cursor() as cursor:

        #Insert into funds table
            sql = """
            INSERT INTO funds (user_id, project_id, amount, source, description)
            VALUES (%s, %s, %s, %s, %s);
            """
            cursor.execute(sql, (user_id, project_id, amount, source, description))

            # Create audit log
            log_sql = """
            INSERT INTO audit_logs (user_id, project_id, amount, category, details)
            VALUES (%s, %s, %s, %s, %s,%s);
            """
            cursor.execute(log_sql, (
                user_id,
                project_id,
                "ADD FUNDS",
                amount,
                "FUNDS",
                f"Funds added from {source}: {description}"
            ))

        connection.commit()
        print("Funds added successfully!")

    finally:
        connection.close()


def add_expense(user_id, project_id, amount, category, description):
    connection = get_connection

    try:
        with connection.cursor() as cursor:

            # VALIDATION RULE
            if amount <= 0:
                print("Expense must be greater than 0")
                return
            
            #INSERT EXPENSE
            sql = """ 
            INSERT INTO expenses (user_id, project_id, amount, source, description)
            VALUES (%s, %s, %s, %s, %s);
            """
        cursor.execute(sql, (user_id, project_id, amount, category, description))

        #AUDIT LOG (AUTOMATIC)
        log_sql = """
        INSERT INTO audit_logs (user_id, project_id, action, amount, category, details)
         VALUES (%s, %s, %s, %s, %s, %s);
        """

        cursor.execute(log_sql,(
            user_id,
            project_id,
            "ADD EXPENSE",
            amount,
            category,
            description
        ))

        connection.commit()
        print("Expense recorded successfully")

    finally:
        connection.close()    


def get_expenses_by_category(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:
            sql = """
                SELECT category, SUM(amount)
                FROM expenses
                WHERE project_id = %s
                GROUP BY category
            """
            cursor.execute(sql, (project_id,))
            return cursor.fetchall()
        
    except Exception as e:
        print("Enter fetching category summary:", e)

    finally:
        connection.close()


def get_total_funds(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:
            sql = """
            SELECT SUM(amount)
            FROM funds
            WHERE project_id = %s;
            """

            cursor.execute(sql, (project_id,))
            result = cursor.fetchone()

            total_funds = result[0] if result[0] is not None else 0
            return total_funds

    except Exception as e:
        print("Error fetching total funds:", e)
        return 0

    finally:
        connection.close() 


def get_total_expenses(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:

            sql = """
            SELECT SUM(amount)
            FROM expenses
            WHERE project_id = %s;
            """

            cursor.execute(sql,(project_id,))
            result = cursor.fetchone()

            total_expenses = result[0] if result[0] is not None else 0

            return total_expenses
        
    except Exception as e:
        print("Error fetching total expenses:", e)
        return 0
    
    finally:
        connection.close()


def get_top_expense_categories(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:

            sql = """
            SELECT category, SUM(amount) AS total_spent
            FROM expenses 
            WHERE project_id = %s
            GROUP BY category 
            ORDER BY total_spent DESC
            LIMIT %s;
            """

            cursor.execute(sql, (project_id, 3))
            top_categories = cursor.fetchall()
            return
            

    except Exception as e:
            print("Error fetching total expenses:", e)
            return []
        
    finally:
            connection.close()


def get_monthly_expenses(project_id):
    connection = get_connection

    try:
        with connection.cursor() as cursor:
            sql = """
            SELECT DATE_FORMAT(date, '%%Y-%%m') AS expense_month, SUM(amount) AS total_spent
            FROM expenses
            WHERE project_id = %s
            GROUP BY expense_month ASC;
            """
            cursor.execute(sql, (project_id,))
            monthly_expenses = cursor.fetchall()
            return monthly_expenses
        
    except Exception as e:
        print("Error fetching monthly expenses:", e)
        return[]
    finally:
        connection.close()