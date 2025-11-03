from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from model import load_model, predict
from io import BytesIO

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:8001"] for stricter security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = load_model()

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        result = predict(model, contents)
        print("✅ Prediction result:", result)  # <-- Add this line
        return JSONResponse(content={"message": "File uploaded successfully", "result": result})
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": f"Error: {str(e)}"})
