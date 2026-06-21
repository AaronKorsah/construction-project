from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database_init import create_tables
from services.auth_service import register_user, verify_user
from services.project_service import create_project, get_projects
from services.finance_service import add_funds, add_expense,get_total_funds,get_total_expenses,get_top_expense_categories,get_expenses_by_category,get_monthly_expenses
from services.audit_service import get_project_history

#Initialize FastAPI
app = FastAPI(title="Construction Finance Tracker API")

@app.on_event("startup")
def start_system():
    create_tables()
    print("System Ready!")


#Pydantic Request Schemas (Data validation rules for the frontend)
class LoginRequest(BaseModel):
    username: str
    password: str

class FundRequest(BaseModel):
    user_id: int
    amount: int
    source: str
    description: str

class ExpenseRequest(BaseModel):
    user_id: int
    amount: int 
    category: str
    description: str


#Authentication Route
@app.post("/api/auth/login")
def login_flow(data: LoginRequest):
    user_id = verify_user(data.username, data.password)
    if not user_id:
        raise HTTPException(status_code=401, detail="Login failed")
    return {"status": "success", "user_id": user_id, "username": data.username}
    

@app.get("/api/projects")
def select_project():
    projects = get_projects()
    return {"projects": projects}


# ==========================================
# 6. FINANCE ROUTES (WRITE/MUTATION OPERATIONS)
# ==========================================
@app.post("/api/projects/{project_id}/funds")
def route_add_funds(project_id: int, data: FundRequest):
    add_funds(data.user_id, project_id, data.amount, data.source, data.description)
    return {"status": "success", "message": "Funds added successfully"}

@app.post("/api/projects/{project_id}/expenses")
def route_add_expense(project_id: int, data: ExpenseRequest):
    add_expense(data.user_id, project_id, data.amount, data.category, data.description)
    return {"status": "success", "message": "Expense logged successfully"}


# ==========================================
# 7. ANALYTICS ROUTES (THE 5 ENGINE READS)
# ==========================================
@app.get("/api/projects/{project_id}/dashboard-summary")
def get_project_dashboard_summary(project_id: int):
    total_funds = get_total_funds(project_id) or 0.0
    total_expenses = get_total_expenses(project_id) or 0.0
    return {
        "total_funds": total_funds,
        "total_expenses": total_expenses,
        "remaining_balance": total_funds - total_expenses
    }

@app.get("/api/projects/{project_id}/analytics/categories")
def get_categories_breakdown(project_id: int):
    return {"categories": get_expenses_by_category(project_id)}

@app.get("/api/projects/{project_id}/analytics/monthly")
def get_monthly_breakdown(project_id: int):
    return {"monthly_history": get_monthly_expenses(project_id)}

@app.get("/api/projects/{project_id}/analytics/top-expenses")
def get_leaderboard_expenses(project_id: int):
    return {"top_categories": get_top_expense_categories(project_id)}


# ==========================================
# 8. AUDIT ROUTE
# ==========================================
@app.get("/api/projects/{project_id}/history")
def view_project_history(project_id: int):
    history = get_project_history(project_id)
    return {"history": history}