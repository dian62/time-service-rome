from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

app = FastAPI(title="time-service-rome")

@app.get("/time/rome/plain")
async def time_rome_plain():
    now_utc = datetime.now(timezone.utc)
    now_rome = now_utc.astimezone(ZoneInfo("Europe/Rome"))
    return PlainTextResponse(now_rome.isoformat())
