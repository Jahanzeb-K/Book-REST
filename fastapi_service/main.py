from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS so your Django website can talk to this service
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class BookTitle(BaseModel):
    title: str

@app.post("/predict-read-time/")
async def predict_time(book: BookTitle):
    # This is where your ML model would go!
    # For now, we'll use a simple logic based on word count
    word_count = len(book.title.split())
    estimated_hours = word_count * 2 # Mock logic
    
    return {
        "title": book.title,
        "estimated_reading_hours": estimated_hours,
        "message": "Analysis complete via FastAPI"
    }