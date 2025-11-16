"""
Shipments API routes
Handles shipment data retrieval and management
"""

from flask import Blueprint, jsonify, request
from models.shipment import Shipment, RiskLevel
from app import db

shipments_bp = Blueprint('shipments', __name__)

@shipments_bp.route('/shipments', methods=['GET'])
def get_shipments():
    """
    GET /api/shipments
    Returns all shipments with optional filtering
    """
    try:
        # Get query parameters
        risk_level = request.args.get('risk_level')
        limit = request.args.get('limit', type=int)
        
        # Build query
        query = Shipment.query
        
        # Apply filters
        if risk_level:
            try:
                risk_enum = RiskLevel(risk_level.title())
                query = query.filter(Shipment.risk_level == risk_enum)
            except ValueError:
                return jsonify({'error': 'Invalid risk level'}), 400
        
        # Apply limit
        if limit:
            query = query.limit(limit)
        
        # Order by risk score (highest first) and ETA
        query = query.order_by(Shipment.risk_score.desc(), Shipment.eta)
        
        # Execute query
        shipments = query.all()
        
        # Convert to JSON
        shipments_data = [shipment.to_dict() for shipment in shipments]
        
        return jsonify({
            'shipments': shipments_data,
            'total': len(shipments_data),
            'filters_applied': {
                'risk_level': risk_level,
                'limit': limit
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@shipments_bp.route('/shipments/<shipment_id>', methods=['GET'])
def get_shipment(shipment_id):
    """
    GET /api/shipments/<id>
    Returns a specific shipment by ID
    """
    try:
        shipment = Shipment.query.get(shipment_id)
        
        if not shipment:
            return jsonify({'error': 'Shipment not found'}), 404
        
        return jsonify(shipment.to_dict())
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@shipments_bp.route('/shipments/stats', methods=['GET'])
def get_shipment_stats():
    """
    GET /api/shipments/stats
    Returns summary statistics about shipments
    """
    try:
        # Count shipments by risk level
        risk_counts = {}
        for risk_level in RiskLevel:
            count = Shipment.query.filter(Shipment.risk_level == risk_level).count()
            risk_counts[risk_level.value.lower()] = count
        
        # Total shipments
        total_shipments = Shipment.query.count()
        
        # High risk percentage
        high_risk_count = risk_counts.get('high', 0)
        high_risk_percentage = (high_risk_count / total_shipments * 100) if total_shipments > 0 else 0
        
        # Average risk score
        avg_risk_score = db.session.query(db.func.avg(Shipment.risk_score)).scalar() or 0
        
        return jsonify({
            'total_shipments': total_shipments,
            'risk_distribution': risk_counts,
            'high_risk_percentage': round(high_risk_percentage, 1),
            'average_risk_score': round(avg_risk_score, 2),
            'last_updated': db.session.query(db.func.max(Shipment.last_updated)).scalar()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500