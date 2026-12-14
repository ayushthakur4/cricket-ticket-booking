from fastapi import FastAPI

app = FastAPI(
    title = "Cricket Ticket Booking Api",
    description = "High-concurrency cricket ticket booking backend",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "message": "Cricket Ticket Booking Api is running!"
    }
@app.get("/health")
async def health():
    return {
        "status":"healthy"
    }