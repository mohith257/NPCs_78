"""
TICE - Threat Intelligence Correlation Engine
Main Flask Application
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from config import config
from core.correlator import ThreatCorrelator
from utils.helpers import validate_ip, is_private_ip, sanitize_input

# Load environment variables first
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Load configuration
env = os.getenv('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Enable CORS
CORS(app)

# Initialize Threat Correlator
correlator = ThreatCorrelator(app.config)

@app.route('/')
def index():
    """Render main dashboard"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Render dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_ip():
    """
    Analyze IP address endpoint
    
    Request JSON:
        {
            "ip_address": "8.8.8.8",
            "use_cache": true
        }
    
    Returns:
        JSON with threat intelligence profile
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data or 'ip_address' not in data:
            return jsonify({
                'error': 'Missing ip_address parameter'
            }), 400
        
        # Sanitize and validate IP
        ip_address = sanitize_input(data['ip_address'])
        
        if not validate_ip(ip_address):
            return jsonify({
                'error': 'Invalid IP address format'
            }), 400
        
        # Check if private IP
        if is_private_ip(ip_address):
            return jsonify({
                'error': 'Cannot analyze private IP addresses',
                'ip_address': ip_address,
                'is_private': True
            }), 400
        
        # Get cache preference
        use_cache = data.get('use_cache', True)
        
        # Analyze IP
        profile = correlator.analyze_ip(ip_address, use_cache=use_cache)
        
        # Return threat profile
        return jsonify(profile.to_dict()), 200
        
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({
            'error': 'Internal server error during analysis',
            'details': str(e)
        }), 500

@app.route('/api/summary/<ip_address>', methods=['GET'])
def get_summary(ip_address):
    """
    Get quick summary for an IP address
    
    Args:
        ip_address: IP address in URL path
        
    Returns:
        JSON with summarized threat data
    """
    try:
        # Sanitize and validate IP
        ip_address = sanitize_input(ip_address)
        
        if not validate_ip(ip_address):
            return jsonify({
                'error': 'Invalid IP address format'
            }), 400
        
        # Get summary
        summary = correlator.get_quick_summary(ip_address)
        
        return jsonify(summary), 200
        
    except Exception as e:
        print(f"Summary error: {e}")
        return jsonify({
            'error': 'Internal server error',
            'details': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'TICE',
        'version': '1.0.0'
    }), 200

@app.route('/api/config', methods=['GET'])
def get_config():
    """Get public configuration information"""
    return jsonify({
        'api_sources': {
            'abuseipdb': bool(app.config['ABUSEIPDB_API_KEY']),
            'virustotal': bool(app.config['VIRUSTOTAL_API_KEY']),
            'ipgeolocation': bool(app.config['IPGEOLOCATION_API_KEY']),
            'greynoise': bool(app.config['GREYNOISE_API_KEY']),
            'shodan': bool(app.config['SHODAN_API_KEY'])
        },
        'scoring_weights': app.config['SCORING_WEIGHTS'],
        'risk_levels': app.config['RISK_LEVELS']
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('cache', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    # Run the application
    print("=" * 50)
    print("🛡️  TICE - Threat Intelligence Correlation Engine")
    print("=" * 50)
    print(f"Environment: {env}")
    print(f"Debug Mode: {app.config['DEBUG']}")
    print(f"Server: http://{app.config['HOST']}:{app.config['PORT']}")
    print("=" * 50)
    
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
