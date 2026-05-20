from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "A.U.R.A V3 Backend Running"}