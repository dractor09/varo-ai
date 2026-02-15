# Backend Setup Instructions

## Python Environment Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Application
```bash
python app.py
```

## Project Structure

- `app.py` - Main Flask application
- `requirements.txt` - Python package dependencies
- `.env` - Environment configuration
- `routes/` - API endpoint handlers
- `models/` - AI/ML model files
- `utils/` - Helper functions and services

## API Specifications

### Base URL
```
http://localhost:5000
```

### Available Endpoints

#### 1. Health Check
```
GET /health
Response: { status: "healthy", message: "..." }
```

#### 2. Predict
```
POST /api/ai/predict
Body: { input: [array of numbers] }
Response: { success: true, prediction: {...}, ... }
```

#### 3. Train Model
```
POST /api/ai/train
Body: { training_data: [[...]], labels: [...] }
Response: { success: true, message: "...", ... }
```

#### 4. Model Info
```
GET /api/ai/info
Response: { success: true, model_info: {...} }
```

## Environment Variables

Edit `.env` file:
- `DEBUG` - Enable debug mode (True/False)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 5000)
- `MODEL_PATH` - Path to AI model file

## Next Steps

1. Implement actual TensorFlow/PyTorch model loading in `AIService`
2. Connect to actual model files in `models/` directory
3. Add database integration for storing predictions
4. Implement proper authentication
5. Add request validation and error handling
