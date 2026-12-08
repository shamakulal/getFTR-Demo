
from fastapi import FastAPI
from schemas import EntitlementRequest

app = FastAPI(
    title="Mock GetFTR Service",
    description="Educational simulation of a GetFTR entitlement API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Mock GetFTR service is running"}


@app.post("/v2.2/entitlements")
def check_entitlements(request: EntitlementRequest):

    results = []

    for doi in request.dois:

        if doi == "10.1038/s41586-020-2649-2":
            result = {
                "doi": doi,
                "statusCode": 200,
                "entitled": "yes",
                "accessType": "open",
                "source": "simulated_open_access",
                "document": "https://publisher.example.org/article/123",
                "vor": [
                    "https://publisher.example.org/article/123/full"
                ],
                "av": []
            }

        elif doi == "10.1000/example-no-access":
            result = {
                "doi": doi,
                "statusCode": 200,
                "entitled": "no",
                "accessType": "paid",
                "source": "simulated_publisher",
                "document": "https://publisher.example.org/article/456",
                "vor": [],
                "av": []
            }

        elif doi == "10.1000/example-uncertain":
            result = {
                "doi": doi,
                "statusCode": 200,
                "entitled": "maybe",
                "accessType": "paid",
                "source": "simulated_publisher",
                "document": "https://publisher.example.org/article/789",
                "vor": [],
                "av": []
            }

        else:
            result = {
                "doi": doi,
                "statusCode": 404,
                "entitled": "maybe",
                "accessType": None,
                "source": None,
                "document": None,
                "vor": [],
                "av": []
            }

        results.append(result)

    return {"entitlements": results}
