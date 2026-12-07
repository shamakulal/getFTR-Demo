
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from schemas import Article

app = FastAPI(
    title="Research Article REST API",
    description="REST API for managing research article metadata",
    version="1.0.0"
)

# Temporary in-memory storage
articles = []


# class Article(BaseModel):
#     doi: str
#     title: str
#     publisher: str
#     journal: str
#     publication_year: int


@app.get("/")
def home():
    return {
        "message": "Welcome to Research Article REST API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# POST: Add an article
@app.post("/articles", status_code=201)
def create_article(article: Article):

    for existing in articles:
        if existing["doi"] == article.doi:
            raise HTTPException(
                status_code=409,
                detail="Article with this DOI already exists"
            )

    articles.append(article.model_dump())

    return {
        "message": "Article created successfully",
        "article": article
    }


# GET: Retrieve all articles
@app.get("/articles")
def get_articles():
    return {
        "total": len(articles),
        "articles": articles
    }
