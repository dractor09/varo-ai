const express = require('express');
const axios = require('axios');

module.exports = function(API_URL) {
  const router = express.Router();
  
  const apiClient = axios.create({
    baseURL: API_URL,
    timeout: 10000
  });

  router.post('/predict', async (req, res) => {
    try {
      const { input } = req.body;
      
      if (!input) {
        return res.status(400).json({
          success: false,
          error: 'Input data is required'
        });
      }

      const response = await apiClient.post('/api/ai/predict', { input });
      
      res.json(response.data);
    } catch (error) {
      console.error('Prediction error:', error.message);
      res.status(500).json({
        success: false,
        error: error.message || 'Error making prediction'
      });
    }
  });

  router.post('/train', async (req, res) => {
    try {
      const { training_data, labels } = req.body;
      
      if (!training_data || !labels) {
        return res.status(400).json({
          success: false,
          error: 'Training data and labels are required'
        });
      }

      const response = await apiClient.post('/api/ai/train', {
        training_data,
        labels
      });
      
      res.json(response.data);
    } catch (error) {
      console.error('Training error:', error.message);
      res.status(500).json({
        success: false,
        error: error.message || 'Error training model'
      });
    }
  });

  router.get('/model-info', async (req, res) => {
    try {
      const response = await apiClient.get('/api/ai/info');
      res.json(response.data);
    } catch (error) {
      console.error('Model info error:', error.message);
      res.status(500).json({
        success: false,
        error: error.message || 'Error getting model info'
      });
    }
  });

  router.get('/health', async (req, res) => {
    try {
      const response = await apiClient.get('/health');
      res.json({ backend: response.data, frontend: 'healthy' });
    } catch (error) {
      res.status(503).json({
        backend: { status: 'unavailable' },
        frontend: 'healthy'
      });
    }
  });

  return router;
};
