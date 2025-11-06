"""
Comprehensive test of the improved threat scoring system
Tests with various IPs to ensure accurate risk assessment
"""
import json
from core.correlator import ThreatCorrelator
from config import Config

def test_ip(ip_address, expected_risk, description):
    """Test an IP address and verify expected risk level"""
    print("\n" + "=" * 70)
    print(f"Testing: {ip_address}")
    print(f"Description: {description}")
    print(f"Expected Risk: {expected_risk.upper()}")
    print("=" * 70)
    
    # Initialize correlator
    config = Config()
    config_dict = {
        'ABUSEIPDB_API_KEY': config.ABUSEIPDB_API_KEY,
        'VIRUSTOTAL_API_KEY': config.VIRUSTOTAL_API_KEY,
        'IPQUALITYSCORE_API_KEY': config.IPQUALITYSCORE_API_KEY,
        'SHODAN_API_KEY': config.SHODAN_API_KEY,
    }
    correlator = ThreatCorrelator(config_dict)
    
    # Analyze IP
    profile = correlator.analyze_ip(ip_address)
    
    # Display results
    print(f"\n📊 Results:")
    print(f"  Threat Score: {profile.threat_score:.2f}/100")
    print(f"  Risk Level: {profile.risk_level.upper()}")
    print(f"  Is Malicious: {profile.is_malicious}")
    print(f"  Confidence: {profile.confidence:.2f}%")
    
    print(f"\n🔍 Source Scores:")
    for source, score in profile.source_scores.items():
        print(f"  {source}: {score}")
    
    print(f"\n🏷️  Categories ({len(profile.categories)}):")
    if profile.categories:
        for cat in profile.categories[:10]:  # Show first 10
            print(f"  - {cat}")
        if len(profile.categories) > 10:
            print(f"  ... and {len(profile.categories) - 10} more")
    else:
        print("  None")
    
    print(f"\n🌐 Network Info:")
    print(f"  ISP: {profile.network_info.get('isp')}")
    print(f"  Organization: {profile.network_info.get('organization')}")
    print(f"  Hosting: {profile.network_info.get('is_hosting')}")
    print(f"  Proxy/VPN: {profile.network_info.get('is_proxy')} / {profile.network_info.get('is_vpn')}")
    print(f"  Tor: {profile.network_info.get('is_tor')}")
    
    # Check whitelisted status
    if 'abuseipdb' in profile.sources:
        abuseipdb_data = profile.sources['abuseipdb']
        if isinstance(abuseipdb_data, dict) and 'data' in abuseipdb_data:
            is_whitelisted = abuseipdb_data['data'].get('isWhitelisted', False)
            print(f"  Whitelisted: {is_whitelisted}")
    
    # Verification
    print(f"\n{'✅' if profile.risk_level == expected_risk else '❌'} Expected: {expected_risk.upper()} | Got: {profile.risk_level.upper()}")
    
    return profile

def main():
    """Run comprehensive tests"""
    print("\n" + "🔬" * 35)
    print("   COMPREHENSIVE THREAT SCORING SYSTEM TEST")
    print("🔬" * 35)
    
    test_cases = [
        # Trusted/Legitimate IPs (should be LOW risk)
        ("8.8.8.8", "low", "Google Public DNS - Trusted Service"),
        ("1.1.1.1", "low", "Cloudflare DNS - Trusted Service"),
        
        # Known malicious IPs (should be HIGH/CRITICAL risk)
        # Note: These may change over time, adjust as needed
        ("185.220.101.1", "high", "Known Tor Exit Node"),
        ("45.142.212.61", "high", "Previously flagged malicious IP"),
    ]
    
    results = []
    for ip, expected, description in test_cases:
        try:
            profile = test_ip(ip, expected, description)
            results.append({
                'ip': ip,
                'description': description,
                'expected': expected,
                'actual': profile.risk_level,
                'score': profile.threat_score,
                'passed': profile.risk_level == expected
            })
        except Exception as e:
            print(f"\n❌ Error testing {ip}: {e}")
            results.append({
                'ip': ip,
                'description': description,
                'expected': expected,
                'actual': 'error',
                'score': 0,
                'passed': False
            })
    
    # Summary
    print("\n\n" + "=" * 70)
    print("📋 TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for r in results if r['passed'])
    total = len(results)
    
    for result in results:
        status = "✅ PASS" if result['passed'] else "❌ FAIL"
        print(f"{status} | {result['ip']:15} | Expected: {result['expected']:8} | Got: {result['actual']:8} | Score: {result['score']:.1f}")
    
    print("\n" + "=" * 70)
    print(f"Results: {passed}/{total} tests passed ({passed/total*100:.0f}%)")
    print("=" * 70)

if __name__ == "__main__":
    main()
