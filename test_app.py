"""
TICE Testing Script
Test the application functionality
"""
import sys
import os

# Test imports
print("=" * 50)
print("🧪 TICE Application Test")
print("=" * 50)
print()

print("1️⃣  Testing Python imports...")
try:
    import flask
    print("   ✅ Flask installed:", flask.__version__)
except ImportError as e:
    print("   ❌ Flask not found:", e)
    sys.exit(1)

try:
    import requests
    print("   ✅ Requests installed:", requests.__version__)
except ImportError as e:
    print("   ❌ Requests not found:", e)
    sys.exit(1)

try:
    from dotenv import load_dotenv
    print("   ✅ Python-dotenv installed")
except ImportError as e:
    print("   ❌ Python-dotenv not found:", e)
    sys.exit(1)

print()
print("2️⃣  Testing project modules...")
try:
    from models.threat_profile import ThreatProfile
    print("   ✅ ThreatProfile model loaded")
except ImportError as e:
    print("   ❌ ThreatProfile import failed:", e)

try:
    from utils.helpers import validate_ip, is_private_ip
    print("   ✅ Helper functions loaded")
except ImportError as e:
    print("   ❌ Helpers import failed:", e)

try:
    from core.scorer import ThreatScorer
    print("   ✅ ThreatScorer loaded")
except ImportError as e:
    print("   ❌ ThreatScorer import failed:", e)

try:
    from api.abuseipdb import AbuseIPDBClient
    print("   ✅ API clients loaded")
except ImportError as e:
    print("   ❌ API clients import failed:", e)

print()
print("3️⃣  Testing IP validation...")
from utils.helpers import validate_ip, is_private_ip

test_ips = [
    ("8.8.8.8", True, False),
    ("192.168.1.1", True, True),
    ("invalid.ip", False, False),
    ("256.1.1.1", False, False),
]

for ip, should_be_valid, should_be_private in test_ips:
    is_valid = validate_ip(ip)
    is_priv = is_private_ip(ip) if is_valid else False
    
    status = "✅" if (is_valid == should_be_valid and is_priv == should_be_private) else "❌"
    print(f"   {status} {ip:20} Valid: {is_valid:5}  Private: {is_priv}")

print()
print("4️⃣  Testing ThreatProfile model...")
try:
    profile = ThreatProfile("8.8.8.8")
    profile.threat_score = 25
    profile.add_category("Test")
    profile.calculate_risk_level()
    print(f"   ✅ Created profile for {profile.ip_address}")
    print(f"   ✅ Risk level: {profile.risk_level}")
    print(f"   ✅ Categories: {profile.categories}")
except Exception as e:
    print(f"   ❌ ThreatProfile test failed: {e}")

print()
print("5️⃣  Testing threat scoring...")
try:
    from core.scorer import ThreatScorer
    scorer = ThreatScorer()
    
    test_profile = ThreatProfile("1.1.1.1")
    test_profile.source_scores = {
        'abuseipdb': 10,
        'virustotal': 15,
        'ipgeolocation': 5
    }
    test_profile.categories = ['Proxy/VPN']
    
    scorer.score_profile(test_profile)
    print(f"   ✅ Calculated threat score: {test_profile.threat_score:.2f}")
    print(f"   ✅ Risk level: {test_profile.risk_level}")
    print(f"   ✅ Confidence: {test_profile.confidence:.2f}%")
except Exception as e:
    print(f"   ❌ Scoring test failed: {e}")

print()
print("6️⃣  Checking configuration...")
try:
    from config import config
    from dotenv import load_dotenv
    load_dotenv()
    
    cfg = config['development']
    print(f"   ✅ Flask environment: {cfg.FLASK_ENV}")
    print(f"   ✅ Debug mode: {cfg.DEBUG}")
    print(f"   ✅ Port: {cfg.PORT}")
    
    # Check API keys
    has_abuseipdb = bool(cfg.ABUSEIPDB_API_KEY)
    has_virustotal = bool(cfg.VIRUSTOTAL_API_KEY)
    has_ipgeo = bool(cfg.IPGEOLOCATION_API_KEY)
    
    print()
    print("   API Keys Status:")
    print(f"   {'✅' if has_abuseipdb else '❌'} AbuseIPDB: {'Configured' if has_abuseipdb else 'Missing'}")
    print(f"   {'✅' if has_virustotal else '❌'} VirusTotal: {'Configured' if has_virustotal else 'Missing'}")
    print(f"   {'✅' if has_ipgeo else '❌'} IPGeolocation: {'Configured' if has_ipgeo else 'Missing'}")
    
    if not (has_abuseipdb or has_virustotal or has_ipgeo):
        print()
        print("   ⚠️  WARNING: No API keys configured!")
        print("   The app will run but won't fetch real threat data.")
        print("   Add your API keys to .env file to enable full functionality.")
    
except Exception as e:
    print(f"   ❌ Config test failed: {e}")

print()
print("=" * 50)
print("✅ Basic tests complete!")
print()
print("To run the application:")
print("   python app.py")
print()
print("Then open: http://localhost:5000")
print("=" * 50)
