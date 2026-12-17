
import os
import secrets
from io import BytesIO

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

app = FastAPI()


class LifestyleData(BaseModel):
    sleep: float = Field(ge=0, le=24)
    water: float = Field(ge=0, le=20)
    stress: int = Field(ge=1, le=5)
    activity: int = Field(ge=0, le=1440)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/generate")
def generate(
    data: LifestyleData,
    x_api_key: str = Header(default="")
):

    expected_key = os.getenv("MINDCARE_API_KEY", "")

    if not expected_key or not secrets.compare_digest(
        x_api_key, expected_key
    ):
        raise HTTPException(status_code=401)

    df = pd.DataFrame({
        "Metric": ["Sleep", "Water", "Stress", "Activity"],
        "Value": [
            data.sleep,
            data.water,
            data.stress,
            data.activity
        ]
    })

    values = np.array(df["Value"])

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    fig.suptitle(
        "MindCare AI - Daily Lifestyle Report",
        fontsize=17,
        fontweight="bold"
    )

    axes[0].bar(
        ["Sleep (hrs)", "Water (L)"],
        values[:2]
    )
    axes[0].set_title("Sleep & Water Intake")
    axes[0].grid(axis="y", alpha=0.2)

    axes[1].bar(
        ["Stress (/5)", "Activity (min)"],
        values[2:]
    )
    axes[1].set_title("Stress & Physical Activity")
    axes[1].grid(axis="y", alpha=0.2)

    plt.tight_layout()

    output = BytesIO()

    fig.savefig(
        output,
        format="png",
        dpi=160,
        bbox_inches="tight"
    )

    plt.close(fig)

    return Response(
        content=output.getvalue(),
        media_type="image/png",
        headers={
            "Content-Disposition":
            'inline; filename="lifestyle-report.png"'
        }
    )
