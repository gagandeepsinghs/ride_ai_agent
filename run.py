import uvicorn

from app.config import settings

if __name__ == "__main__":
    print("\n" + "="*50)
    print(" 🚀 RIDE AI AGENT IS RUNNING")
    print(f" 👉 CLICK HERE TO OPEN UI: http://{settings.HOST}:{settings.PORT}/ui")
    print("="*50 + "\n")

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )