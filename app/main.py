from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv, find_dotenv
import os
from app.routes import campaign_routes

# ✅ Initialize the FastAPI app first
app = FastAPI(
    title="Multi-Modal Campaign Asset Generator",
    description="Generates ad copy, image prompts, and assets from a campaign brief.",
    version="1.0.0"
)

# ✅ Mount frontend folder for static files
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# ✅ Route for serving frontend
@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")

# ✅ Include campaign routes
app.include_router(campaign_routes.router, prefix="/campaign", tags=["Campaign"])

# ✅ Load environment variables from .env
env_path = find_dotenv()
load_dotenv(dotenv_path=env_path)

'''
print(f"🧭 .env file loaded from: {env_path if env_path else '❌ Not found'}")
print("🔍 Loaded key prefix:", (os.getenv('OPENAI_API_KEY') or '')[:12])
'''

#Health check route
@app.get("/health")
def health():
    return {"message": "Multi-Modal Campaign Generator API is running"}
