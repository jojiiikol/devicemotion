import uvicorn
from fastapi import FastAPI
from starlette.staticfiles import StaticFiles

app = FastAPI(title="Device Motion", version="1.0")
app.mount("/static", StaticFiles(directory="app/staticfiles"), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)