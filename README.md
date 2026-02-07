# Visual Code Debugger

AI-powered debugging assistant that analyzes error screenshots and provides solutions.

## Features
- 📸 Upload error screenshots for AI analysis
- 🤖 GPT-4 Vision analyzes stack traces and error messages
- 💡 Get detailed explanations and code fixes
- ❓ Ask quick debugging questions
- 🎯 Step-by-step solutions

## Setup Instructions (Windows)

### 1. Install Python
- Download Python 3.11+ from python.org
- Check "Add Python to PATH" during installation

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up OpenAI API Key
- Get your API key from platform.openai.com
- Create a `.env` file in the project root
- Add: `OPENAI_API_KEY=your-key-here`

### 5. Run the Backend
```bash
python main.py
```

The API will start at http://localhost:8000

### 6. Open the Frontend
- Open `index.html` in your web browser
- Or use Live Server in VS Code

## Usage

### Analyzing Screenshots
1. Take a screenshot of your error message (Windows Key + Shift + S)
2. Drag and drop the image into the app
3. Click "Analyze This Error"
4. Get AI-powered explanation and fixes!

### Quick Questions
1. Type your debugging question
2. Click "Ask AI"
3. Get instant answers

## Tips
- Include the full stack trace in your screenshot
- Make sure error messages are readable
- Try specific questions for better answers

## Technologies Used
- **Backend**: FastAPI, Python
- **AI**: OpenAI GPT-4 Vision
- **Frontend**: HTML, CSS, JavaScript

## Troubleshooting

**"Error connecting to server"**
- Make sure the backend is running (`python main.py`)
- Check that port 8000 is available

**"Invalid API key"**
- Verify your OpenAI API key in the `.env` file
- Make sure you have credits in your OpenAI account

**Image won't upload**
- Only PNG, JPG, JPEG, and GIF files are supported
- Try a smaller file size (under 5MB)
