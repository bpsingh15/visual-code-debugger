from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import base64
from openai import OpenAI
import os
from dotenv import load_dotenv
from PIL import Image
import io

# Load environment variables
load_dotenv()

app = FastAPI(title="Visual Code Debugger")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/")
async def root():
    return {"message": "Visual Code Debugger API is running!"}

@app.post("/analyze-error")
async def analyze_error(file: UploadFile = File(...)):
    """
    Endpoint to analyze error screenshots using GPT-4 Vision
    """
    try:
        # Read the uploaded image
        contents = await file.read()
        
        # Validate it's an image
        try:
            image = Image.open(io.BytesIO(contents))
            image.verify()
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        # Convert image to base64
        base64_image = base64.b64encode(contents).decode('utf-8')
        
        # Call OpenAI GPT-4 Vision API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """You are an expert programming debugger. Analyze this error message/stack trace screenshot and provide:

1. **Error Summary**: What the error is in simple terms
2. **Root Cause**: Why this error is happening
3. **Solution**: Step-by-step fix with code snippets
4. **Prevention**: How to avoid this error in the future

Format your response clearly with these sections."""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=1500
        )
        
        # Extract the response
        analysis = response.choices[0].message.content
        
        return JSONResponse(content={
            "success": True,
            "analysis": analysis,
            "model_used": "gpt-4o"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/quick-question")
async def quick_question(question: dict):
    """
    Endpoint for quick debugging questions without images
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful programming assistant. Provide concise, accurate debugging help."
                },
                {
                    "role": "user",
                    "content": question.get("text", "")
                }
            ],
            max_tokens=800
        )
        
        answer = response.choices[0].message.content
        
        return JSONResponse(content={
            "success": True,
            "answer": answer
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
