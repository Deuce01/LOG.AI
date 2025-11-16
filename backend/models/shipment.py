"""
Shipment data model
Represents a shipment with risk scoring
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from enum import Enum

db = SQLAlchemy()

class RiskLevel(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class Shipment(db.Model):
    __tablename__ = 'shipments'
    
    # Primary key
    id = db.Column(db.String(50), primary_key=True)
    
    # Shipment details
    origin_port = db.Column(db.String(100), nullable=False)
    destination_port = db.Column(db.String(100), nullable=False)
    
    # Current location
    current_lat = db.Column(db.Float, nullable=False)
    current_lng = db.Column(db.Float, nullable=False)
    current_location_name = db.Column(db.String(200))
    
    # Timing
    eta = db.Column(db.DateTime, nullable=False)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Risk assessment
    risk_level = db.Column(db.Enum(RiskLevel), default=RiskLevel.LOW)
    risk_score = db.Column(db.Float, default=0.0)  # 0-100 scale
    risk_reason = db.Column(db.Text)
    risk_factors = db.Column(db.JSON)  # Store multiple risk factors
    
    # Cargo details
    cargo_type = db.Column(db.String(100))
    cargo_value = db.Column(db.Float)
    container_count = db.Column(db.Integer)
    
    # Carrier information
    carrier = db.Column(db.String(100))
    vessel_name = db.Column(db.String(100))
    
    def to_dict(self):
        """Convert shipment to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'origin_port': self.origin_port,
            'destination_port': self.destination_port,
            'current_location': {
                'lat': self.current_lat,
                'lng': self.current_lng,
                'name': self.current_location_name
            },
            'eta': self.eta.isoformat() if self.eta else None,
            'last_updated': self.last_updated.isoformat() if self.last_updated else None,
            'risk': {
                'level': self.risk_level.value if self.risk_level else 'Low',
                'score': self.risk_score,
                'reason': self.risk_reason,
                'factors': self.risk_factors or []
            },
            'cargo': {
                'type': self.cargo_type,
                'value': self.cargo_value,
                'container_count': self.container_count
            },
            'carrier': {
                'name': self.carrier,
                'vessel': self.vessel_name
            }
        }
    
    def get_risk_color(self):
        """Get color code for risk level"""
        color_map = {
            RiskLevel.LOW: '#28a745',    # Green
            RiskLevel.MEDIUM: '#ffc107', # Yellow
            RiskLevel.HIGH: '#dc3545'    # Red
        }
        return color_map.get(self.risk_level, '#6c757d')  # Default gray