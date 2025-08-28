from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api.routes.auth_routes import router as auth_router
from app.api.routes.me_routes import router as me_router
from app.api.routes.upload_routes import router as upload_router
from app.api.routes.symptom_routes import router as symptom_router
from app.api.middleware.auth_middleware import AuthMiddleware

app = FastAPI(
    title="Authentication & File Upload API",
    description="API with authentication (signup, login, profile) and file upload functionality",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*", 
        "http://localhost:3000",    
        "http://localhost:8080",  
        "http://172.17.200.228:3000", 
        "http://172.17.200.228:8000",
        "http://172.17.200.168:3000",
        "http://172.17.200.168:8000",

        "http://172.17.200.228", 
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)


# Include routers
app.include_router(auth_router, prefix="/api", tags=["Authentication"])
app.include_router(me_router, prefix="/api", tags=["Current User"])
app.include_router(upload_router, prefix="/api", tags=["File Uploads"])
app.include_router(symptom_router, prefix="/api", tags=["Symptom Analysis"])

@app.get("/")
def hello():
    return {
        "status": 200,
        "message": "Server is Running",
        "version": "1.0.0",
        
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Authentication server is running properly",
        "services": {
            "authentication": "enabled",
            "database": "connected",
            "jwt_tokens": "enabled",
            "file_upload": "enabled",
            "cloudinary_storage": "enabled",
            "ai_analysis": "enabled"
        }
    }

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": str(exc),
            "status_code": 500
        }
    )