# Text Processing API

A Flask API that summarizes text and translates it to Hindi using Google's Gemini AI.

## Setup Instructions

### 1. Get your Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the API key

### 2. Set Environment Variable
```bash
# Option 1: Set for current session
export GEMINI_API_KEY="your-api-key-here"

# Option 2: Add to your shell profile (permanent)
echo 'export GEMINI_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### 3. Install Dependencies
```bash
pip3 install flask langchain-google-genai requests
```

### 4. Run the Application
```bash
python3 lambda_function.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### GET `/` 
Returns API information and usage instructions.

### GET `/health`
Health check endpoint.

### POST `/process`
Processes text by summarizing and translating to Hindi.

**Request Body:**
```json
{
    "text": "Your text here"
}
```

**Response:**
```json
{
    "summary": "Summary of the text",
    "translation": "Hindi translation of the summary"
}
```
