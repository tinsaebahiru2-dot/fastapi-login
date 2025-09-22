from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Fake username and password for demo
VALID_USERNAME = "admin"
VALID_PASSWORD = "1234"

@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    # Show empty login page
    return templates.TemplateResponse(
        "login.html",
        {"request": request, "message": "", "username": ""}
    )

@app.post("/", response_class=HTMLResponse)
async def login(request: Request,
                username: str = Form(...),
                password: str = Form(...)):
    if username == VALID_USERNAME and password == VALID_PASSWORD:
        return HTMLResponse(f"<h2>Welcome, {username}!</h2>")
    else:
        # Reload page with an error message and preserve username
        return templates.TemplateResponse(
            "login.html",
            {
                "request": request,
                "message": "Invalid username or password",
                "username": username
            }
        )