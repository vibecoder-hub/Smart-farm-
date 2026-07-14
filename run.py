"""
Entry-point convenience wrapper.
Run:  python run.py
"""
import uvicorn
from app.config import get_settings

if __name__ == "__main__":
    settings = get_settings()
    print("""
╔══════════════════════════════════════════════════════╗
║         KisanMitra – AI Smart Farming Advisor        ║
║         Powered by IBM Granite · watsonx.ai          ║
╚══════════════════════════════════════════════════════╝
    """)
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=(settings.app_env == "development"),
        log_level=settings.log_level.lower(),
    )
