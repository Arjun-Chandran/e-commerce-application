from fastapi import FastAPI, Request, Depends, HTTPException, status, Form, Cookie
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.services import (
    register_user, login_user, get_user_profile, get_products,
    get_product, create_order, get_user_orders, verify_token
)
from app.config import settings
from pathlib import Path
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Frontend", version="1.0.0")

# Setup templates and static files
BASE_DIR = Path(__file__).resolve().parent
APP_DIR = BASE_DIR / "app"

# Templates are in app/templates
templates = Jinja2Templates(directory=str(APP_DIR / "templates"))

# Create static directory if it doesn't exist
static_dir = APP_DIR / "static"
static_dir.mkdir(exist_ok=True)

# Ensure CSS directory exists
css_dir = static_dir / "css"
css_dir.mkdir(exist_ok=True)

app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

def get_current_user(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        return None
    payload = verify_token(token)
    return payload

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, current_user: dict = Depends(get_current_user)):
    products = await get_products()
    return templates.TemplateResponse("home.html", {
        "request": request,
        "products": products,
        "current_user": current_user
    })

@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.post("/register", response_class=HTMLResponse)
async def register(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    password_confirm: str = Form(...)
):
    try:
        if password != password_confirm:
            return templates.TemplateResponse("register.html", {
                "request": request,
                "error": "Passwords do not match"
            }, status_code=400)
        
        await register_user(full_name, email, password)
        return RedirectResponse(url="/login", status_code=302)
    except Exception as e:
        logger.error(f"Registration error: {e}")
        return templates.TemplateResponse("register.html", {
            "request": request,
            "error": "Registration failed. Email may already be registered."
        }, status_code=400)

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login", response_class=HTMLResponse)
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...)
):
    try:
        result = await login_user(email, password)
        response = RedirectResponse(url="/dashboard", status_code=302)
        response.set_cookie("access_token", result["access_token"])
        response.set_cookie("user_id", str(result["user_id"]))
        return response
    except Exception as e:
        logger.error(f"Login error: {e}")
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error": "Invalid email or password"
        }, status_code=400)

@app.get("/logout")
def logout():
    response = RedirectResponse(url="/", status_code=302)
    response.delete_cookie("access_token")
    response.delete_cookie("user_id")
    return response

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, current_user: dict = Depends(get_current_user)):
    if not current_user:
        return RedirectResponse(url="/login", status_code=302)
    
    user_id = int(current_user.get("sub", 0))
    user_profile = await get_user_profile(user_id)
    products = await get_products()
    orders = await get_user_orders(user_id)
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "user": user_profile,
        "products": products,
        "orders": orders,
        "current_user": current_user
    })

@app.get("/products", response_class=HTMLResponse)
async def products_page(request: Request, current_user: dict = Depends(get_current_user)):
    products = await get_products()
    return templates.TemplateResponse("products.html", {
        "request": request,
        "products": products,
        "current_user": current_user
    })

@app.get("/product/{product_id}", response_class=HTMLResponse)
async def product_detail(
    product_id: int,
    request: Request,
    current_user: dict = Depends(get_current_user)
):
    product = await get_product(product_id)
    return templates.TemplateResponse("product_detail.html", {
        "request": request,
        "product": product,
        "current_user": current_user
    })

@app.post("/order")
async def create_order_endpoint(
    product_id: int = Form(...),
    quantity: int = Form(...),
    request: Request = None,
    current_user: dict = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
    user_id = int(current_user.get("sub", 0))
    try:
        order = await create_order(user_id, product_id, quantity)
        return RedirectResponse(url="/dashboard", status_code=302)
    except Exception as e:
        logger.error(f"Order creation error: {e}")
        return RedirectResponse(url="/dashboard", status_code=302)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
