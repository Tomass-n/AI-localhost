from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from model import llm
import time
import logging


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
logger = logging.getLogger(__name__)

logging.basicConfig(filename="myapp.log", level=logging.INFO)


class Item(BaseModel):
    role: str
    content: str


@app.post("/chat")
def chat(item: Item):

    if item.role not in ["user", "assistant", "system"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid role. Must be 'user', 'assistant', or 'system'.",  # noqa: E501
        )
    elif not item.content:
        raise HTTPException(status_code=400, detail="Content cannot be empty.")

    if llm is None:
        raise HTTPException(status_code=500, detail="Model not loaded.")

    if len(item.content) > 2048:
        raise HTTPException(
            status_code=400,
            detail="Content exceeds maximum length of 2048 characters.",  # noqa: E501
        )
    try:
        start_time = time.time()
        response = llm.create_chat_completion(
            messages=[{"role": item.role, "content": item.content}],
            # noqa: E501
        )

    except Exception as e:
        logger.error(
            {"error": str(e), "input": {"role": item.role, "content": item.content}}  # noqa: E501
        )
        raise HTTPException(status_code=500, detail=f"Error generating response: {e}")  # noqa: E501
    end_time = time.time()

    logger.info(
        f"Request OK | content: {item.content[:50]} | time: {end_time - start_time:.2f}s"  # noqa: E501
    )
    return {
        "response": response["choices"][0]["message"]["content"],
        "time": f"{end_time - start_time:.2f} seconds",
    }
