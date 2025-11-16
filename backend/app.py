"""
LogiRisk AI Backend API
Main Flask application entry point
"""

from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize database
db = SQLAlchemy(app)

# Import routes after app initialization to avoid circular imports
from routes.shipments import shipments_bp
from routes.analysis import analysis_bp

# Register blueprints
app.register_blueprint(shipments_bp, url_prefix='/api')
app.register_blueprint(analysis_bp, url_prefix='/api')

@app.route('/')
def health_check():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'service': 'LogiRisk AI API',
        'version': '1.0.0'
    }

@app.route('/api/health')
def api_health():
    """API health check with database connectivity"""
    try:
        # Test database connection
        db.session.execute('SELECT 1')
        db_status = 'connected'
    except Exception as e:
        db_status = f'error: {str(e)}'
    
    return {
        'status': 'healthy',
        'database': db_status,
        'service': 'LogiRisk AI API'
    }

if __name__ == '__main__':
    # Create tables if they don't exist
    with app.app_context():
        db.create_all()
    
    # Run the application
    app.run(host='0.0.0.0', port=5000, debug=True)