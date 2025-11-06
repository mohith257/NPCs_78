"""
Quick test script to verify all 5 APIs are integrated
"""
from config import config
from core.correlator import ThreatCorrelator

print("=" * 60)
print("🧪 TICE Integration Test")
print("=" * 60)

# Initialize correlator
correlator = ThreatCorrelator(config['development'])

print("\n✅ API Clients Initialized:")
print(f"   - AbuseIPDB: {'✓' if correlator.abuseipdb.api_key else '✗'}")
print(f"   - VirusTotal: {'✓' if correlator.virustotal.api_key else '✗'}")
print(f"   - IPQualityScore: {'✓' if correlator.ipqualityscore.api_key else '✗'}")
print(f"   - Shodan: {'✓' if correlator.shodan.api_key else '✗'}")
print(f"   - IP-API: ✓ (no key needed)")

print("\n📊 Scoring Weights:")
weights = config['development'].SCORING_WEIGHTS
total = sum(weights.values())
for source, weight in weights.items():
    if weight > 0:
        print(f"   - {source}: {int(weight * 100)}%")
print(f"   Total: {int(total * 100)}%")

print("\n🔍 Testing IP analysis...")
print("   Analyzing: 8.8.8.8 (Google DNS)")

try:
    profile = correlator.analyze_ip("8.8.8.8", use_cache=True)
    
    print(f"\n✅ Analysis Complete!")
    print(f"   Threat Score: {profile.threat_score}")
    print(f"   Risk Level: {profile.risk_level}")
    print(f"   Sources Used: {len(profile.sources)}")
    print(f"   Sources: {', '.join(profile.sources.keys())}")
    
    if profile.source_scores:
        print(f"\n   Individual Scores:")
        for source, score in profile.source_scores.items():
            print(f"      {source}: {score}")
    
    print(f"\n   Network Info:")
    print(f"      ISP: {profile.network_info.get('isp', 'Unknown')}")
    print(f("      Country: {profile.geolocation.get('country', 'Unknown')}")
    print(f"      VPN: {profile.network_info.get('is_vpn', False)}")
    print(f"      Proxy: {profile.network_info.get('is_proxy', False)}")
    print(f"      Tor: {profile.network_info.get('is_tor', False)}")
    
    if profile.ports:
        print(f"\n   Open Ports: {len(profile.ports)}")
        print(f"      {profile.ports[:10]}")
    
    print("\n" + "=" * 60)
    print("🎉 All Systems Operational!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
