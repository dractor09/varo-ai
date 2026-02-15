const express = require('express');
const router = express.Router();

router.get('/', (req, res) => {
  res.render('index', {
    title: 'Varo AI - Aplikasi AI Pintar',
    apiUrl: process.env.API_URL || 'http://localhost:5000'
  });
});

router.get('/dashboard', (req, res) => {
  res.render('dashboard', {
    title: 'Dashboard'
  });
});

module.exports = router;
