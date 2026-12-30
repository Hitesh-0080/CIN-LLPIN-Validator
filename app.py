import csv
import io

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse,StreamingResponse
from pydantic import BaseModel

from validator import validate_cin
from cin_parser import extract_cin_details
from llpin_validator import validate_llpin

app = FastAPI(
    title="CIN & LLPIN Validator",
    description="API for validating CIN and LLPIN identifiers",
    version="1.0.0"
)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("static/index.html")

class IdentifierRequest(BaseModel):
    identifier: str

class BulkIdentifierRequest(BaseModel):
    identifiers: list[str]

@app.post("/validate")
def validate_identifier(request: IdentifierRequest):

    identifier = request.identifier.strip().upper()
    if not identifier:
        return {
            "type": "Unknown",
            "status": "Invalid",
            "message": "Identifier cannot be empty"
        }

    if len(identifier) == 21:

        is_valid, message = validate_cin(identifier)

        if is_valid:
            details = extract_cin_details(identifier)

            return {
                "type": "CIN",
                "status": "Valid",
                "message": message,
                "details": details
            }

        return {
            "type": "CIN",
            "status": "Invalid",
            "message": message
        }

    elif len(identifier) == 8:

        is_valid, message = validate_llpin(identifier)

        return {
            "type": "LLPIN",
            "status": "Valid" if is_valid else "Invalid",
            "message": message
        }

    return {
        "type": "Unknown",
        "status": "Invalid",
        "message": "Incorrect identifier length"
    }
@app.post("/validate/bulk")
def validate_bulk(request: BulkIdentifierRequest):

    results = []

    for identifier in request.identifiers:

        identifier = identifier.strip().upper()
        if not identifier:

            result = {
                "identifier": "",
                "type": "Unknown",
                "status": "Invalid",
                "message": "Identifier cannot be empty"
            }

            results.append(result)
            continue

        if len(identifier) == 21:

            is_valid, message = validate_cin(identifier)

            result = {
                "identifier": identifier,
                "type": "CIN",
                "status": "Valid" if is_valid else "Invalid",
                "message": message
            }

            if is_valid:
                result["details"] = extract_cin_details(identifier)

        elif len(identifier) == 8:

            is_valid, message = validate_llpin(identifier)

            result = {
                "identifier": identifier,
                "type": "LLPIN",
                "status": "Valid" if is_valid else "Invalid",
                "message": message
            }

        else:

            result = {
                "identifier": identifier,
                "type": "Unknown",
                "status": "Invalid",
                "message": "Incorrect identifier length"
            }

        results.append(result)

    valid_count = sum(1 for item in results if item["status"] == "Valid")

    return {
        "total": len(results),
        "valid_count": valid_count,
        "invalid_count": len(results) - valid_count,
        "results": results
    }
@app.post("/validate/bulk/csv")
def download_bulk_csv(request: BulkIdentifierRequest):

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Identifier",
        "Type",
        "Status",
        "Listing Status",
        "State",
        "Incorporation Year",
        "Company Type",
        "Message"
    ])

    for identifier in request.identifiers:

        identifier = identifier.strip().upper()

        listing_status = ""
        state = ""
        incorporation_year = ""
        company_type = ""

        if not identifier:
            identifier_type = "Unknown"
            is_valid = False
            message = "Identifier cannot be empty"

        elif len(identifier) == 21:

            identifier_type = "CIN"
            is_valid, message = validate_cin(identifier)

            if is_valid:
                details = extract_cin_details(identifier)

                listing_status = details["listing_status"]
                state = details["state_name"]
                incorporation_year = details["incorporation_year"]
                company_type = details["company_type"]

        elif len(identifier) == 8:

            identifier_type = "LLPIN"
            is_valid, message = validate_llpin(identifier)

        else:
            identifier_type = "Unknown"
            is_valid = False
            message = "Incorrect identifier length"

        writer.writerow([
            identifier,
            identifier_type,
            "Valid" if is_valid else "Invalid",
            listing_status,
            state,
            incorporation_year,
            company_type,
            message
        ])

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=validation_results.csv"
        }
    )