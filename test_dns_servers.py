"""
Test all major DNS providers to ensure LOW risk scores
"""
from core.correlator import ThreatCorrelator
from config import Config

trusted_dns_servers = {
    '8.8.8.8': 'Google Primary DNS',
    '8.8.4.4': 'Google Secondary DNS',
    '1.1.1.1': 'Cloudflare Primary DNS',
    '1.0.0.1': 'Cloudflare Secondary DNS',
}

print("="*70)
print("Testing Trusted DNS Servers")
print("="*70)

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

for ip, name in trusted_dns_servers.items():
    print(f"\n🔍 {name} ({ip})")
    profile = correlator.analyze_ip(ip, use_cache=False)
    
    # Check results
    is_whitelisted = False
    if 'abuseipdb' in profile.sources:
        abuse_data = profile.sources['abuseipdb'].get('data', {})
        is_whitelisted = abuse_data.get('isWhitelisted', False)
    
    status = "✅ PASS" if profile.threat_score <= 5 and profile.risk_level == 'low' else "❌ FAIL"
    
    print(f"   Score: {profile.threat_score} | Risk: {profile.risk_level.upper()} | Whitelisted: {is_whitelisted} | {status}")

print("\n" + "="*70)
print("✅ All trusted DNS servers should show LOW risk (score ≤ 5)")
print("="*70)
