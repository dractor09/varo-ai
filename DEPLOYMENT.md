# 🚀 Deployment Guide - Varo AI

Deploy Varo AI ke production menggunakan **Vercel (Frontend)** dan **Railway (Backend)**.

## 📋 Prerequisites

1. **GitHub Account** - https://github.com
2. **Vercel Account** - https://vercel.com (gratis)
3. **Railway Account** - https://railway.app (gratis dengan $5/bulan)

## 🔧 Step 1: Siapkan Git Repository

### 1.1 Initialize Git
```bash
cd "c:\Users\userr\Documents\varo ai"
git init
git add .
git commit -m "Initial commit - Varo AI Project"
```

### 1.2 Push ke GitHub
```bash
# Buat repository baru di GitHub (https://github.com/new)
# Kemudian:

git remote add origin https://github.com/YOUR_USERNAME/varo-ai.git
git branch -M main
git push -u origin main
```

## 📱 Step 2: Deploy Frontend ke Vercel

### Metode 1: Via Web UI (Paling Mudah)
1. Buka https://vercel.com
2. Login dengan GitHub
3. Click **"Add New Project"**
4. Select repository `varo-ai`
5. Configure project:
   - **Framework**: Node.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build` (atau kosongkan jika tidak ada)
   - **Output Directory**: `.`
   - **Environment Variables**:
     - `API_URL`: https://varo-ai-backend.railway.app/api
6. Click **"Deploy"**

Vercel akan otomatis deploy setiap kali Anda push ke GitHub!

### Vercel URL
Setelah deploy, frontend akan tersedia di:
```
https://varo-ai.vercel.app
```

## 🐍 Step 3: Deploy Backend ke Railway

### 3.1 Via Web UI
1. Buka https://railway.app
2. Login dengan GitHub
3. Click **"New Project"**
4. Click **"Deploy from GitHub repo"**
5. Select repository `varo-ai`
6. Configure:
   - **Root Directory**: `backend`
   - **Select Service**: Python
7. Railway akan auto-detect Procfile

### 3.2 Configure Environment Variables di Railway
1. Buka project di Railway
2. Go to **Settings** → **Variables**
3. Add:
   ```
   FLASK_ENV=production
   DEBUG=False
   PORT=5000
   ```

### 3.3 Deploy
- Click **"Deploy"**
- Railway akan otomatis build dan deploy

### Railway URL
Setelah deploy, backend akan tersedia di:
```
https://varo-ai-backend.railway.app
```

## ✅ Step 4: Connect Frontend ke Backend

Edit `.env` di frontend dan update:
```
API_URL=https://varo-ai-backend.railway.app
```

Atau set di Vercel dashboard:
```
API_URL = https://varo-ai-backend.railway.app
```

## 🔗 Final URLs

| Service | URL |
|---------|-----|
| **Frontend** | https://varo-ai.vercel.app |
| **Backend API** | https://varo-ai-backend.railway.app |
| **Health Check** | https://varo-ai-backend.railway.app/health |

## 📝 Environment Variables

### Vercel (Frontend)
```
API_URL=https://varo-ai-backend.railway.app
```

### Railway (Backend)
```
FLASK_ENV=production
DEBUG=False
PORT=5000
```

## 🔄 Continuous Deployment

Setiap kali Anda push ke GitHub:
- ✅ Vercel otomatis deploy frontend
- ✅ Railway otomatis deploy backend

Tidak perlu manual deploy!

## 🐛 Troubleshooting

### Frontend error: "Cannot connect to API"
- Pastikan Backend URL benar di environment variables
- Check CORS settings di Flask backend

### Backend error: "Port not available"
- Railway akan auto-assign port
- Jangan hardcode port, gunakan `os.getenv('PORT', 5000)`

### Build error
- Pastikan `requirements.txt` sudah update
- Pastikan `package.json` di frontend valid

## 📚 Useful Commands

```bash
# Test locally sebelum deploy
cd frontend && npm run dev
cd backend && python app.py

# View logs di Railway
railway logs

# View logs di Vercel
vercel logs
```

## ✨ Selesai!

Varo AI sudah live di production! 🎉

- Visit: https://varo-ai.vercel.app
- Test predictions & model info
- Check backend health: https://varo-ai-backend.railway.app/health

---

**Need Help?**
- Vercel Docs: https://vercel.com/docs
- Railway Docs: https://docs.railway.app
- Flask Deployment: https://flask.palletsprojects.com/deploying/
