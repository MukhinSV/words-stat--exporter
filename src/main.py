import sys
import uvicorn
from fastapi import FastAPI
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.api.files import router as files_router

app = FastAPI()
app.include_router(files_router)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", reload=True)
