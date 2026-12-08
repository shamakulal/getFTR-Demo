
from access_indicators import process_entitlement

sample = {
    "doi": "10.1038/s41586-020-2649-2",
    "entitled": "yes",
    "accessType": "open",
    "document": "https://publisher.example.org/article/123",
    "vor": ["https://publisher.example.org/article/123/full"],
    "av": []
}

result = process_entitlement(sample)

print(result)
