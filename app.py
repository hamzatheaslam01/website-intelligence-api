from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from parser import parse_html

app = FastAPI(title="Website Intelligence API")


class ParseRequest(BaseModel):
    html: str
    base_url: str = ""


@app.get("/")
def root():
    return {
        "status": "online",
        "service": "Website Intelligence API"
    }


@app.post("/parse")
def parse(request: ParseRequest):

    # Prevent parser from crashing on empty HTML
    if not request.html or not request.html.strip():
        raise HTTPException(
            status_code=400,
            detail="No HTML content provided."
        )

    return parse_html(request.html, request.base_url)