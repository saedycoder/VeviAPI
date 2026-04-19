from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/dashboard")
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@router.get("/login")
async def login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/register")
async def register(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.get("/admin")
async def admin(request: Request):
    return templates.TemplateResponse("admin.html", {"request": request})

@router.get("/api-keys")
async def api_keys(request: Request):
    return templates.TemplateResponse("api_keys.html", {"request": request})

@router.get("/usage")
async def usage(request: Request):
    return templates.TemplateResponse("usage.html", {"request": request})

@router.get("/recharge")
async def recharge(request: Request):
    return templates.TemplateResponse("recharge.html", {"request": request})

@router.get("/settings")
async def settings(request: Request):
    return templates.TemplateResponse("settings.html", {"request": request})

@router.get("/admin/users")
async def admin_users(request: Request):
    return templates.TemplateResponse("admin_users.html", {"request": request})

@router.get("/admin/keys")
async def admin_keys(request: Request):
    return templates.TemplateResponse("admin_keys.html", {"request": request})

@router.get("/admin/models")
async def admin_models(request: Request):
    return templates.TemplateResponse("admin_models.html", {"request": request})

@router.get("/admin/pricing")
async def admin_pricing(request: Request):
    return templates.TemplateResponse("admin_pricing.html", {"request": request})

@router.get("/admin/providers")
async def admin_providers(request: Request):
    return templates.TemplateResponse("admin_providers.html", {"request": request})

@router.get("/admin/usage")
async def admin_usage(request: Request):
    return templates.TemplateResponse("admin_usage.html", {"request": request})

@router.get("/admin/settings")
async def admin_settings(request: Request):
    return templates.TemplateResponse("admin_settings.html", {"request": request})

@router.get("/debug-logs")
async def debug_logs(request: Request):
    return templates.TemplateResponse("debug_logs.html", {"request": request})

@router.get("/models")
async def models(request: Request):
    return templates.TemplateResponse("models.html", {"request": request})

@router.get("/chat")
async def chat(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

@router.get("/easydoc")
async def easydoc(request: Request):
    return templates.TemplateResponse("easydoc.html", {"request": request})

@router.get("/models-public")
async def models_public(request: Request):
    return templates.TemplateResponse("models_public.html", {"request": request})

@router.get("/models-iframe", response_class=HTMLResponse)
async def models_iframe():
    """返回模型列表HTML（用于iframe显示）"""
    file_path = os.path.join(os.path.dirname(__file__), "..", "templates", "models_iframe.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@router.get("/admin/redemption")
async def admin_redemption(request: Request):
    return templates.TemplateResponse("admin_redemption.html", {"request": request})
