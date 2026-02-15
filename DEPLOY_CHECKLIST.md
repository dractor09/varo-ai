# 🚀 Deploy Varo AI - Quick Checklist

Ikuti langkah-langkah ini untuk deploy aplikasi ke production dalam 10 menit!

## ☑️ Pre-Deployment Checklist

### Local Testing
- [ ] Backend berjalan: `python app.py` (port 5000)
- [ ] Frontend berjalan: `npm run dev` (port 3000)
- [ ] Bisa buka http://localhost:3000
- [ ] Test predict feature
- [ ] Test backend health: http://localhost:5000/health

### Git Setup
- [ ] Sudah install Git
- [ ] Sudah buat GitHub account
- [ ] Sudah upload project ke GitHub

## 🔗 Step 1: GitHub Setup (5 menit)

```bash
cd "c:\Users\userr\Documents\varo ai"

# Initialize Git
git init
git add .
git commit -m "Initial commit - Varo AI"

# Push ke GitHub
# 1. Buat repo baru di https://github.com/new
# 2. Nama: varo-ai
# 3. Kemudian:

git remote add origin https://github.com/YOUR_USERNAME/varo-ai.git
git branch -M main
git push -u origin main
```

## 📱 Step 2: Deploy Frontend (2 menit)

1. Buka https://vercel.com/new
2. Login dengan GitHub
3. Select repo: `varo-ai`
4. **Framework**: Node.js
5. **Root Directory**: `frontend`
6. **Environment Variables**:
   - Key: `API_URL`
   - Value: `https://varo-ai-backend.railway.app`
7. Click **Deploy** ✅

**Frontend URL akan menjadi**: `https://varo-ai.vercel.app`

## 🐍 Step 3: Deploy Backend (3 menit)

1. Buka https://railway.app/login
2. Login dengan GitHub
3. Click **New Project**
4. Select **Deploy from GitHub**
5. Select repo: `varo-ai`
6. **Root Directory**: `backend`
7. **Service Type**: Python
8. Wait untuk build...
9. Go to **Settings** → **Variables**
   - `FLASK_ENV`: `production`
   - `DEBUG`: `False`
10. Deploy selesai ✅

**Backend URL akan di-generate otomatis** (lihat di Railway dashboard)

## ✅ Step 4: Verify Deployment

Setelah deploy:

1. **Test Frontend**: https://varo-ai.vercel.app
   - [ ] Halaman load dengan baik
   - [ ] Input form terlihat
   - [ ] Styling responsive

2. **Test Backend Health**: https://varo-ai-backend.railway.app/health
   - [ ] Mendapat response: `{"status": "healthy"}`

3. **Test Predict**: Di frontend, coba buat prediksi
   - [ ] Input data, klik "Buat Prediksi"
   - [ ] Mendapat hasil (bahkan kalau placeholder)

## 🔄 Continuous Deployment Setup

Setiap kali push ke GitHub, akan otomatis deploy:

```bash
# Ketika develop, push ke GitHub
git add .
git commit -m "Update AI model"
git push origin main

# Vercel & Railway otomatis deploy dalam 2-5 menit
```

## 🎯 Final Check

| Item | Status | URL |
|------|--------|-----|
| Frontend | ✅ | https://varo-ai.vercel.app |
| Backend | ✅ | https://varo-ai-backend.railway.app |
| Health Check | ✅ | /health endpoint working |
| Predictions | ✅ | Frontend dapat connect ke Backend |

## 💡 Next Steps

1. **Monitor Deployments**:
   - Vercel dashboard: https://vercel.com/dashboard
   - Railway dashboard: https://railway.app/dashboard

2. **Setup Custom Domain** (Optional):
   - Frontend: https://vercel.com/docs/concepts/projects/custom-domains
   - Backend: https://docs.railway.app/guides/public-networking

3. **Add Database** (Optional):
   - Railway punya PostgreSQL integrated
   - Add di Railway dashboard

4. **Enable Analytics** (Optional):
   - Check Vercel Analytics
   - Railway metrics

## 🆘 Troubleshooting

### "Cannot connect to API"
- [ ] Check API_URL di Vercel environment variables
- [ ] Verify backend di Railway deployed successfully
- [ ] Check Railway logs untuk error

### "Build failed"
- [ ] Check logs di Vercel/Railway dashboard
- [ ] Verify requirements.txt valid
- [ ] Verify package.json valid

### "CORS Error"
- [ ] Flask CORS sudah enabled di app.py
- [ ] Check Origin headers
- [ ] Restart Railway backend

---

## 📞 Support

- Vercel Docs: https://vercel.com/docs
- Railway Docs: https://docs.railway.app
- GitHub Help: https://docs.github.com

**Selamat! Varo AI sudah live! 🎉**
