"""
Comprehensive Test Suite - All IP Types
Tests trusted IPs, malicious IPs, and APT-linked IPs
"""
from core.correlator import ThreatCorrelator
from config import Config

test_cases = {
    "Trusted Services": {
        '8.8.8.8': {'name': 'Google Primary DNS', 'expected': 'LOW', 'max_score': 5},
        '8.8.4.4': {'name': 'Google Secondary DNS', 'expected': 'LOW', 'max_score': 5},
        '1.1.1.1': {'name': 'Cloudflare Primary DNS', 'expected': 'LOW', 'max_score': 5},
    },
    "Malicious IPs": {
        '103.56.115.6': {'name': 'Botnet/Brute Force', 'expected': 'CRITICAL', 'min_score': 85},
    },
    "APT-Linked IPs": {
        '45.142.212.61': {'name': 'Nation-State Actors', 'expected': 'CRITICAL', 'min_score': 85},
    }
}

print("="*80)
print("🧪 COMPREHENSIVE THREAT INTELLIGENCE TEST SUITE")
print("="*80)

config = Config()
config_dict = {
    'ABUSEIPDB_API_KEY': config.ABUSEIPDB_API_KEY,
    'VIRUSTOTAL_API_KEY': config.VIRUSTOTAL_API_KEY,
    'IPQUALITYSCORE_API_KEY': config.IPQUALITYSCORE_API_KEY,
    'SHODAN_API_KEY': config.SHODAN_API_KEY,
    'ALIENVAULT_OTX_API_KEY': config.ALIENVAULT_OTX_API_KEY,
    'SCORING_WEIGHTS': {}
}

correlator = ThreatCorrelator(config_dict)

total_tests = 0
passed_tests = 0

for category, ips in test_cases.items():
    print(f"\n{'='*80}")
    print(f"📋 Category: {category}")
    print(f"{'='*80}")
    
    for ip, details in ips.items():
        total_tests += 1
        print(f"\n🔍 Testing: {details['name']} ({ip})")
        
        profile = correlator.analyze_ip(ip, use_cache=False)
        
        # Get whitelist status
        is_whitelisted = False
        if 'abuseipdb' in profile.sources:
            abuse_data = profile.sources.get('abuseipdb', {}).get('data', {})
            is_whitelisted = abuse_data.get('isWhitelisted', False)
        
        # Check if test passed
        passed = True
        if 'max_score' in details:
            passed = profile.threat_score <= details['max_score']
        elif 'min_score' in details:
            passed = profile.threat_score >= details['min_score']
        
        risk_match = profile.risk_level.upper() == details['expected']
        overall_pass = passed and risk_match
        
        if overall_pass:
            passed_tests += 1
            status = "✅ PASS"
        else:
            status = "❌ FAIL"
        
        print(f"   Score: {profile.threat_score:.1f} | Risk: {profile.risk_level.upper()} | Expected: {details['expected']} | {status}")
        
        # Show source scores
        print(f"   Sources: ", end="")
        for source, score in profile.source_scores.items():
            print(f"{source}={score:.0f} ", end="")
        print()
        
        # Show MITRE intelligence if available
        mitre = profile.mitre_intelligence
        if mitre.get('found'):
            apt_count = len(mitre.get('threat_actors', []))
            otx_count = mitre.get('otx_pulse_count', 0)
            print(f"   MITRE: {apt_count} APT groups, {otx_count} OTX pulses, Confidence: {mitre.get('confidence', 'NONE')}")
            
            if apt_count > 0:
                print(f"   APT Groups: ", end="")
                for actor in mitre['threat_actors'][:3]:
                    print(f"{actor.get('name')} ({actor.get('attribution', 'Unknown')}), ", end="")
                print()
        
        # Show whitelisted status
        if is_whitelisted:
            print(f"   ⚠️  Whitelisted by AbuseIPDB")
        
        # Show categories for malicious IPs
        if profile.categories:
            print(f"   Categories: {', '.join(profile.categories[:5])}")

print(f"\n{'='*80}")
print(f"📊 TEST SUMMARY")
print(f"{'='*80}")
print(f"Total Tests: {total_tests}")
print(f"Passed: {passed_tests}")
print(f"Failed: {total_tests - passed_tests}")
print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
print(f"{'='*80}")

if passed_tests == total_tests:
    print("🎉 ALL TESTS PASSED! System is working correctly!")
else:
    print("⚠️  Some tests failed. Review the results above.")
