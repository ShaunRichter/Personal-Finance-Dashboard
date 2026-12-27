from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Personal Finance Dashboard API"}