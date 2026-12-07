
import json
import requests

doi = "10.1038/s41586-020-2649-2"

url = f"https://api.crossref.org/works/doi/{doi}"

response = requests.get(url, timeout=20)

response.raise_for_status()

article = response.json()["message"]

metadata = {
    "doi": article.get("DOI"),
    "title": article.get("title", [""])[0],
    "publisher": article.get("publisher"),
    "journal": article.get("container-title", [""])[0],
    "type": article.get("type"),
    "authors": [
        f"{a.get('given', '')} {a.get('family', '')}".strip()
        for a in article.get("author", [])
    ]
}

with open("articles.json", "w", encoding="utf-8") as file:
    json.dump(metadata, file, indent=4)

print("Article metadata saved successfully!")