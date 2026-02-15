from flask import Blueprint, request, jsonify
from utils.ai_service import AIService

ai_bp = Blueprint('ai', __name__, url_prefix='/api/ai')

# Initialize AI Service
ai_service = AIService()

@ai_bp.route('/predict', methods=['POST'])
def predict():
    """
    Make prediction using AI model
    Expected JSON: {"input": "data_here"}
    """
    try:
        data = request.get_json()
        
        if not data or 'input' not in data:
            return jsonify({'error': 'Input data is required'}), 400
        
        input_data = data['input']
        
        # Make prediction
        result = ai_service.predict(input_data)
        
        return jsonify({
            'success': True,
            'input': input_data,
            'prediction': result,
            'message': 'Prediction completed successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error during prediction'
        }), 500

@ai_bp.route('/train', methods=['POST'])
def train():
    """
    Train the AI model with new data
    Expected JSON: {"training_data": [...], "labels": [...]}
    """
    try:
        data = request.get_json()
        
        if not data or 'training_data' not in data or 'labels' not in data:
            return jsonify({'error': 'Training data and labels are required'}), 400
        
        training_data = data['training_data']
        labels = data['labels']
        
        # Train model
        result = ai_service.train(training_data, labels)
        
        return jsonify({
            'success': True,
            'message': 'Model training completed',
            'result': result
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'Error during training'
        }), 500

@ai_bp.route('/info', methods=['GET'])
def model_info():
    """Get information about the current model"""
    try:
        info = ai_service.get_model_info()
        return jsonify({
            'success': True,
            'model_info': info
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
