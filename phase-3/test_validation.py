from schemas import Article
from pydantic import ValidationError

try:
    article = Article(
        doi="invalid-doi",
        title="Example Article",
        publisher="Nature",
        journal="Nature",
        publication_year=2020
    )

    print("Validation passed:", article)

except ValidationError as error:
    print("Validation failed!")
    print(error)