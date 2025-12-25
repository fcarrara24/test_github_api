# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import os

app = FastAPI(title="GitHub Issues API Backend")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")  # Imposta il tuo token GitHub come variabile d'ambiente
GITHUB_API_URL = "https://api.github.com"

# Schema per creare un'issue
class IssueCreate(BaseModel):
    title: str
    body: str = None
    assignees: list[str] = []

# Endpoint di test
@app.get("/")
async def root():
    return {"message": "Backend GitHub Issues attivo"}

# Listare issue di un repository
@app.get("/repos/{owner}/{repo}/issues")
async def list_issues(owner: str, repo: str):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    async with httpx.AsyncClient() as client:
        response = await client.get(url, headers=headers)
        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=response.json())
        return response.json()

# Creare una nuova issue
@app.post("/repos/{owner}/{repo}/issues")
async def create_issue(owner: str, repo: str, issue: IssueCreate):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=issue.dict(), headers=headers)
        if response.status_code != 201:
            raise HTTPException(status_code=response.status_code, detail=response.json())
        return response.json()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
