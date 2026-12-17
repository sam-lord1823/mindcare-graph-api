import os
import secrets

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from api.generate import create_graph


app = FastAPI(title="MindCare AI Graph API")


class HealthData(BaseModel):
    sleep: float = Field(ge=0, le=24)
    water: float = Field(ge=0, le=20)
    stress: float = Field(ge=0, le=10)
    activity: float = Field(ge=0, le=1440)


@app.get("/")
def home():
    return {
        "message": "MindCare AI Graph API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/generate")
def generate_graph(
    data: HealthData,
    x_api_key: str = Header(default="")
):
    # Read the secret from Vercel environment variables
    expected_key = os.environ.get("MINDCARE_API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=500,
            detail="API key is not configured on the server"
        )

    # Verify the key
    if not secrets.compare_digest(x_api_key, expected_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    # Generate the PNG graph
    png_data = create_graph(
        sleep=data.sleep,
        water=data.water,
        stress=data.stress,
        activity=data.activity
    )

    return Response(
        content=png_data,
        media_type="image/png",
        headers={
            "Content-Disposition": "inline; filename=mindcare-report.png"
        }
    )
