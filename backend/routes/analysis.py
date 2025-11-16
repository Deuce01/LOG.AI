"""
AI Risk Analysis API routes
Handles AI-powered risk analysis for shipments
"""

from flask import Blueprint, jsonify, request
from models.shipment import Shipment, RiskLevel
from services.ai_analyst import AIAnalyst
import os

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/analyze-risk', methods=['POST'])
def analyze_risk():
    """
    POST /api/analyze-risk
    Analyzes risk for a specific shipment using AI
    """
    try:
        # Get request data
        data = request.get_json()
        if not data or 'shipment_id' not in data:
            return jsonify({'error': 'shipment_id is required'}), 400
        
        shipment_id = data['shipment_id']
        
        # Get shipment from database
        shipment = Shipment.query.get(shipment_id)
        if not shipment:
            return jsonify({'error': 'Shipment not found'}), 404
        
        # Check if shipment has high risk (AI analysis only for high-risk shipments)
        if shipment.risk_level != RiskLevel.HIGH:
            return jsonify({
                'error': 'AI analysis is only available for high-risk shipments',
                'current_risk_level': shipment.risk_level.value
            }), 400
        
        # Initialize AI analyst
        ai_analyst = AIAnalyst(api_key=os.getenv('OPENAI_API_KEY'))
        
        # Perform AI analysis
        analysis_result = ai_analyst.analyze_shipment_risk(shipment)
        
        return jsonify({
            'shipment_id': shipment_id,
            'analysis': analysis_result,
            'timestamp': analysis_result.get('timestamp'),
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'status': 'failed'
        }), 500

@analysis_bp.route('/risk-factors', methods=['GET'])
def get_risk_factors():
    """
    GET /api/risk-factors
    Returns available risk factors and their descriptions
    """
    try:
        risk_factors = {
            'weather': {
                'name': 'Weather Events',
                'description': 'Storms, cyclones, and severe weather conditions',
                'severity_levels': ['Low', 'Medium', 'High', 'Extreme']
            },
            'port_congestion': {
                'name': 'Port Congestion',
                'description': 'Port delays and congestion issues',
                'severity_levels': ['Minor', 'Moderate', 'Severe']
            },
            'labor_disputes': {
                'name': 'Labor Disputes',
                'description': 'Port strikes and labor-related disruptions',
                'severity_levels': ['Threatened', 'Active', 'Resolved']
            },
            'customs_delays': {
                'name': 'Customs Delays',
                'description': 'Customs processing and regulatory delays',
                'severity_levels': ['Minor', 'Significant', 'Major']
            },
            'security_issues': {
                'name': 'Security Concerns',
                'description': 'Security threats and geopolitical risks',
                'severity_levels': ['Low', 'Elevated', 'High', 'Critical']
            }
        }
        
        return jsonify({
            'risk_factors': risk_factors,
            'total_factors': len(risk_factors)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500