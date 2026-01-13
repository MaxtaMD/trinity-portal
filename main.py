from fastapi import FastAPI, Request, Form, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from mangum import Mangum
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/verify")
async def verify(key: str = Form(...)):
    response = RedirectResponse(url="/dashboard", status_code=303)
    response.set_cookie(key="trinity_auth", value="granted", httponly=True, samesite="lax")
    return response

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    pending = []
    try:
        kv_list = await request.state.env.TRINITY_REQUESTS.list()
        pending = [item.name for item in kv_list.keys]
    except:
        pending = ["No Data Found"]
    return templates.TemplateResponse("dashboard.html", {"request": request, "pending_uids": pending})

handler = Mangum(app)
