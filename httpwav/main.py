from fastapi import FastAPI
from fastapi.responses import FileResponse
import uvicorn

app = FastAPI()

@app.get("/test_input.wav")
async def get_test_input():
  return FileResponse("audio_files/test_input.wav")

if __name__ == "__main__":
  uvicorn.run(app, host='0.0.0.0', port=2584)