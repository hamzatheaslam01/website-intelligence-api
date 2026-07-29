from fastapi import FastAPI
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
    return parse_html(request.html, request.base_url)