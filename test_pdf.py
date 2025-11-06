"""
Quick test script for PDF generation
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reports.pdf_generator import PDFReportGenerator

# Test data
test_profile = {
    'ip_address': '8.8.8.8',
    'threat_score': 25,
    'risk_level': 'low',
    'is_malicious': False,
    'confidence': 85,
    'geolocation': {
        'country': 'United States',
        'region': 'California',
        'city': 'Mountain View',
        'isp': 'Google LLC',
        'org': 'Google Public DNS'
    },
    'network_info': {
        'is_vpn': False,
        'is_proxy': False,
        'is_tor': False,
        'is_hosting': True,
        'is_bot': False
    },
    'categories': [
        {'name': 'DNS Server', 'severity': 'low'},
        {'name': 'Public Infrastructure', 'severity': 'low'}
    ],
    'sources': [
        {'name': 'AbuseIPDB', 'queried': True, 'weight': 30},
        {'name': 'VirusTotal', 'queried': True, 'weight': 25},
        {'name': 'IPQualityScore', 'queried': True, 'weight': 20},
        {'name': 'Shodan', 'queried': False, 'weight': 15},
        {'name': 'IP-API', 'queried': True, 'weight': 10}
    ],
    'ports': [
        {'port': 53, 'service': 'dns', 'product': 'Google DNS'},
        {'port': 443, 'service': 'https', 'product': 'Unknown'}
    ],
    'vulnerabilities': [],
    'ml_prediction': {
        'available': False,
        'message': 'ML model not trained yet'
    }
}

print("🔧 Testing PDF generation...")
try:
    generator = PDFReportGenerator()
    pdf_bytes = generator.generate_report(test_profile)
    
    # Save to file for testing
    with open('test_report.pdf', 'wb') as f:
        f.write(pdf_bytes)
    
    print(f"✅ PDF generated successfully!")
    print(f"📄 File size: {len(pdf_bytes)} bytes")
    print(f"💾 Saved as: test_report.pdf")
    print("\n✅ PDF generation test PASSED!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
