
import re

def validate_doi(doi):

    if not doi:
        return False

    doi = doi.strip()

    pattern = r"^10\.\d{4,9}/\S+$"

    if re.match(pattern, doi):
        return True

    return False


test_dois = [
    "10.1038/s41586-020-2649-2",
    "10.1234/example.001",
    "invalid-doi",
    "",
    "shama.29102910"
]

for doi in test_dois:

    result = validate_doi(doi)

    print(doi, ":", result)
