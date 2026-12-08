
def process_entitlement(entitlement):

    doi = entitlement.get("doi")
    status_code = entitlement.get("statusCode")
    entitled = entitlement.get("entitled")

    if status_code == 404:
        access_status = "Not Found"

    elif entitled == "yes":
        access_status = "Accessible"

    elif entitled == "no":
        access_status = "Not Accessible"

    elif entitled == "maybe":
        access_status = "Access Uncertain"

    else:
        access_status = "Unknown"

    return {
        "doi": doi,
        "access_status": access_status,
        "entitled": entitled,
        "access_type": entitlement.get("accessType"),
        "publisher_page": entitlement.get("document"),
        "full_text_links": entitlement.get("vor", []),
        "alternative_links": entitlement.get("av", [])
    }


def process_entitlement_response(response):

    entitlements = response.get("entitlements", [])

    return [
        process_entitlement(item)
        for item in entitlements
    ]
