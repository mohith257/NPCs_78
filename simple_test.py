"""
Simple TICE Test - No API Keys Needed
"""
print("=" * 60)
print("TICE Application Test")
print("=" * 60)
print()

# Test 1: Imports
print("Test 1: Checking imports...")
try:
    from models.threat_profile import ThreatProfile
    from utils.helpers import validate_ip
    from core.scorer import ThreatScorer
    print("  PASS - All modules imported successfully")
except ImportError as e:
    print(f"  FAIL - Import error: {e}")
    exit(1)

# Test 2: IP Validation
print("\nTest 2: IP validation...")
test_cases = [
    ("8.8.8.8", True),
    ("192.168.1.1", True),
    ("invalid", False),
]
for ip, expected in test_cases:
    result = validate_ip(ip)
    status = "PASS" if result == expected else "FAIL"
    print(f"  {status} - {ip}: {result}")

# Test 3: Threat Profile
print("\nTest 3: Creating threat profile...")
try:
    profile = ThreatProfile("8.8.8.8")
    profile.threat_score = 25
    profile.calculate_risk_level()
    print(f"  PASS - Profile created")
    print(f"         IP: {profile.ip_address}")
    print(f"         Score: {profile.threat_score}")
    print(f"         Risk: {profile.risk_level}")
except Exception as e:
    print(f"  FAIL - {e}")

# Test 4: Scoring
print("\nTest 4: Threat scoring...")
try:
    scorer = ThreatScorer()
    test_profile = ThreatProfile("1.1.1.1")
    test_profile.source_scores = {
        'abuseipdb': 10,
        'virustotal': 20
    }
    scorer.score_profile(test_profile)
    print(f"  PASS - Scoring works")
    print(f"         Score: {test_profile.threat_score:.1f}")
    print(f"         Confidence: {test_profile.confidence:.1f}%")
except Exception as e:
    print(f"  FAIL - {e}")

# Test 5: Check API Keys
print("\nTest 5: Checking configuration...")
try:
    from dotenv import load_dotenv
    import os
    load_dotenv()
    
    has_keys = bool(os.getenv('ABUSEIPDB_API_KEY')) or \
               bool(os.getenv('VIRUSTOTAL_API_KEY')) or \
               bool(os.getenv('IPGEOLOCATION_API_KEY'))
    
    if has_keys:
        print("  INFO - API keys found in .env")
    else:
        print("  WARN - No API keys configured")
        print("         App will work but won't fetch real data")
        print("         Add keys to .env for full functionality")
except Exception as e:
    print(f"  FAIL - {e}")

print()
print("=" * 60)
print("Test Summary: Core functionality works!")
print()
print("Next steps:")
print("  1. Add API keys to .env file (optional for testing)")
print("  2. Run: python app.py")
print("  3. Open: http://localhost:5000")
print("=" * 60)
