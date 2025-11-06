"""
Test the fixed scoring system with Google DNS (8.8.8.8)
This should show LOW risk, not MEDIUM risk
"""
import json
from core.correlator import ThreatCorrelator
from config import Config

def test_google_dns():
    """Test that Google DNS (8.8.8.8) shows low risk"""
    print("=" * 60)
    print("Testing Fixed Threat Scoring System")
    print("=" * 60)
    print("\nAnalyzing 8.8.8.8 (Google DNS)")
    print("Expected: LOW RISK (score < 20)")
    print("-" * 60)
    
    # Initialize correlator with config dict
    config = Config()
    config_dict = {
        'ABUSEIPDB_API_KEY': config.ABUSEIPDB_API_KEY,
        'VIRUSTOTAL_API_KEY': config.VIRUSTOTAL_API_KEY,
        'IPQUALITYSCORE_API_KEY': config.IPQUALITYSCORE_API_KEY,
        'SHODAN_API_KEY': config.SHODAN_API_KEY,
    }
    correlator = ThreatCorrelator(config_dict)
    
    # Analyze IP
    profile = correlator.analyze_ip("8.8.8.8")
    
    # Display results
    print(f"\n✓ Threat Score: {profile.threat_score:.2f}")
    print(f"✓ Risk Level: {profile.risk_level.upper()}")
    print(f"✓ Is Malicious: {profile.is_malicious}")
    print(f"✓ Confidence: {profile.confidence:.2f}")
    
    print("\n--- Source Scores ---")
    for source, score in profile.source_scores.items():
        print(f"  {source}: {score}")
    
    print("\n--- Categories ---")
    if profile.categories:
        for cat in profile.categories:
            print(f"  - {cat}")
    else:
        print("  No threat categories (as expected for whitelisted IP)")
    
    print("\n--- Network Info ---")
    print(f"  ISP: {profile.network_info.get('isp')}")
    print(f"  Organization: {profile.network_info.get('organization')}")
    print(f"  Is Hosting: {profile.network_info.get('is_hosting')}")
    print(f"  Is Proxy: {profile.network_info.get('is_proxy')}")
    print(f"  Is VPN: {profile.network_info.get('is_vpn')}")
    
    # Check if whitelisted
    if 'abuseipdb' in profile.sources:
        abuseipdb_data = profile.sources['abuseipdb']
        if isinstance(abuseipdb_data, dict) and 'data' in abuseipdb_data:
            is_whitelisted = abuseipdb_data['data'].get('isWhitelisted', False)
            print(f"  Whitelisted (AbuseIPDB): {is_whitelisted}")
    
    # Verification
    print("\n" + "=" * 60)
    if profile.risk_level == 'low' and profile.threat_score < 20:
        print("✅ TEST PASSED: Google DNS correctly shows LOW RISK")
    elif profile.risk_level == 'medium':
        print("❌ TEST FAILED: Still showing MEDIUM RISK")
        print(f"   Score is {profile.threat_score:.2f}, should be < 20")
    else:
        print(f"⚠️  UNEXPECTED: Risk level is {profile.risk_level.upper()}")
    print("=" * 60)
    
    return profile

if __name__ == "__main__":
    test_google_dns()
