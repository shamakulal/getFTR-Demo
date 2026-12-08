
import requests

from fastapi import FastAPI, HTTPException

from schemas import EntitlementRequest
from access_indicators import process_entitlement_response


app = FastAPI(
    title="Mini GetFTR Integrator",
    description="Educational simulation of a GetFTR integrator",
    version="1.0.0"
)


MOCK_GETFTR_URL = "http://127.0.0.1:8002/v2.2/entitlements"


@app.get("/")
def home():
    return {
        "message": "Mini GetFTR Integrator is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/check-access")
def check_access(request: EntitlementRequest):

    try:
        response = requests.post(
            MOCK_GETFTR_URL,
            json=request.model_dump(exclude_none=True),
            timeout=10
        )

        response.raise_for_status()

        getftr_response = response.json()

        processed_results = process_entitlement_response(
            getftr_response
        )

        return {
            "message": "Entitlement information processed",
            "total": len(processed_results),
            "articles": processed_results
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="Mock GetFTR service timed out"
        )

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Mock GetFTR service"
        )

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=f"Mock GetFTR request failed: {str(error)}"
        )
