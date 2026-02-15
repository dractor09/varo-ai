# Varo AI - Full Stack Application

Aplikasi AI pintar dengan backend Python (TensorFlow/PyTorch) dan frontend Node.js/Express.

## 📋 Struktur Proyek

```
varo-ai/
├── backend/                  # Python Flask Backend
│   ├── models/              # AI Models
│   ├── routes/              # API Routes
│   ├── utils/               # Utility Functions
│   ├── app.py              # Flask Application
│   ├── requirements.txt     # Python Dependencies
│   └── .env                # Environment Variables
│
├── frontend/               # Node.js Express Frontend
│   ├── routes/            # Express Routes
│   ├── views/             # EJS Templates
│   ├── public/            # Static Files
│   ├── server.js          # Express Server
│   ├── package.json       # NPM Dependencies
│   └── .env              # Environment Variables
│
└── .github/              # GitHub Configuration
    └── copilot-instructions.md
```

## 🚀 Cara Menggunakan

### 1. Setup Backend (Python)

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python app.py
```

Backend akan berjalan di `http://localhost:5000`

### 2. Setup Frontend (Node.js)

Di terminal baru:

```bash
# Navigate to frontend folder
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
# atau untuk production:
npm start
```

Frontend akan berjalan di `http://localhost:3000`

## 📡 API Endpoints

### Health Check
- `GET /health` - Check backend status

### AI Prediction
- `POST /api/ai/predict` - Make prediction
  ```json
  {
    "input": [1, 2, 3, 4, 5]
  }
  ```

### Model Training
- `POST /api/ai/train` - Train model
  ```json
  {
    "training_data": [[1,2,3], [4,5,6]],
    "labels": [0, 1]
  }
  ```

### Model Info
- `GET /api/ai/info` - Get model information

## 🔧 Konfigurasi

### Backend (.env)
```
DEBUG=True
HOST=0.0.0.0
PORT=5000
MODEL_PATH=models/model.h5
```

### Frontend (.env)
```
PORT=3000
API_URL=http://localhost:5000
NODE_ENV=development
```

## 📦 Dependencies

### Backend
- Flask 3.0.0
- TensorFlow 2.14.0
- PyTorch 2.1.0
- Scikit-learn 1.3.1
- NumPy, Pandas

### Frontend
- Express 4.18.2
- EJS (Template Engine)
- Axios (HTTP Client)
- Nodemon (Development)

## 🎯 Fitur

✅ REST API untuk AI predictions
✅ Model training endpoint
✅ Beautiful UI dengan EJS templates
✅ Responsive design
✅ CORS support
✅ Error handling
✅ Environment configuration

## � Deployment

Varo AI sudah siap untuk production deployment!

### Quick Deploy
1. **Frontend**: Deploy ke Vercel (gratis)
2. **Backend**: Deploy ke Railway (gratis dengan kredit)

Ikuti panduan lengkap di [DEPLOY_CHECKLIST.md](DEPLOY_CHECKLIST.md) atau [DEPLOYMENT.md](DEPLOYMENT.md)

### Production URLs
- **Frontend**: https://varo-ai.vercel.app
- **Backend API**: https://varo-ai-backend.railway.app
- **Health Check**: https://varo-ai-backend.railway.app/health

### Features
✅ Auto-deploy dengan GitHub integration
✅ Environment variables management
✅ Continuous Deployment (CI/CD)
✅ Monitoring dan logs
✅ Free tier available

## 💡 Next Steps

1. Ganti placeholder AI model dengan model TensorFlow/PyTorch yang sebenarnya
2. Tambahkan authentication jika diperlukan
3. Setup database untuk menyimpan predictions
4. Tambahkan unit tests
5. Setup custom domain (optional)
6. Add monitoring dan analytics

## 📝 Notes

- Pastikan Python 3.8+ terinstall
- Pastikan Node.js 14+ terinstall
- Backend harus running sebelum frontend bisa make predictions
- Untuk development, gunakan `npm run dev` di frontend (dengan nodemon)

## 🤝 Support

Untuk pertanyaan atau issues, silakan buat issue di repository ini.

---

**Dibuat dengan ❤️ untuk Varo AI**
