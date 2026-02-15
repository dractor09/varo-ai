# Frontend Setup Instructions

## Node.js Environment Setup

### 1. Install Dependencies
```bash
npm install
```

### 2. Development Mode
```bash
npm run dev
```
This uses nodemon for automatic restart on file changes.

### 3. Production Mode
```bash
npm start
```

## Project Structure

- `server.js` - Main Express server
- `package.json` - Node.js dependencies
- `.env` - Environment configuration
- `routes/` - Route handlers and API proxies
- `views/` - EJS template files
- `public/` - Static assets (CSS, JS, images)

## API Routes

### Web Routes
```
GET /        - Home page
GET /dashboard - Dashboard page (coming soon)
```

### API Routes (Proxy to Backend)
```
POST /api/predict       - Make prediction
POST /api/train         - Train model
GET /api/model-info     - Get model information
GET /api/health         - Check backend health
```

## Environment Variables

Edit `.env` file:
- `PORT` - Server port (default: 3000)
- `API_URL` - Backend API URL (default: http://localhost:5000)
- `NODE_ENV` - Environment (development/production)

## Key Features

✅ Express.js server with CORS support
✅ EJS templating engine for dynamic pages
✅ Beautiful and responsive UI
✅ API proxy for secure backend communication
✅ Error handling and client-side validation
✅ Real-time loading indicators

## Building the UI

The main UI is in `views/index.ejs`:
- Input form for data entry
- Real-time prediction results
- Model information display
- Responsive design with gradient styling

## Next Steps

1. Customize the UI/styling in EJS templates
2. Add more pages and components
3. Implement user authentication
4. Add data visualization charts
5. Setup session management
6. Deploy to hosting platform

## Development Tips

- Use `npm run dev` during development for automatic reload
- Check browser console for client-side errors
- Check terminal for server-side errors
- Make sure backend is running before testing predictions
- Modify `.env` to connect to different backend URL
