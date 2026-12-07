
import requests

doi = "10.1038/s41586-020-2649-2"

url = f"https://api.crossref.org/works/doi/{doi}"

response = requests.get(url, timeout=20)

if response.status_code == 200:

    article = response.json()["message"]

    print("\nARTICLE DETAILS")

    print("DOI:", article.get("DOI"))
    print("Title:", article.get("title", [""])[0])
    print("Publisher:", article.get("publisher"))

    authors = article.get("author", [])

    print("\nAUTHORS:")

    for author in authors:
        name = (
            author.get("given", "")
            + " "
            + author.get("family", "")
        )
        print(name.strip())

    print("\nPUBLICATION DATE:")

    date_info = (
        article.get("published-print")
        or article.get("published-online")
        or article.get("created")
    )

    print(date_info.get("date-parts") if date_info else "Unknown")

else:
    print("API Error:", response.status_code)