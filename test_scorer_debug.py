"""
Debug MITRE scoring for 45.142.212.61
"""
import json
from core.correlator import ThreatCorrelator
from config import Config

print("="*60)
print("Debugging MITRE Scoring for 45.142.212.61")
print("="*60)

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

# Analyze the IP
print("\n🔍 Analyzing...")
profile = correlator.analyze_ip('45.142.212.61', use_cache=False)  # Force fresh analysis

print(f"\n📊 THREAT PROFILE:")
print(f"   Threat Score: {profile.threat_score}")
print(f"   Risk Level: {profile.risk_level}")

print(f"\n📈 SOURCE SCORES:")
for source, score in profile.source_scores.items():
    print(f"   {source}: {score}")

print(f"\n🎯 MITRE INTELLIGENCE:")
print(f"   Found: {profile.mitre_intelligence.get('found')}")
print(f"   APT Attribution: {profile.mitre_intelligence.get('has_apt_attribution')}")
print(f"   Confidence: {profile.mitre_intelligence.get('confidence')}")

threat_actors = profile.mitre_intelligence.get('threat_actors', [])
print(f"\n🔥 THREAT ACTORS ({len(threat_actors)}):")
for actor in threat_actors:
    print(f"   • {actor.get('name')} ({actor.get('mitre_id')})")
    print(f"     Attribution: {actor.get('attribution')}")
    print(f"     Description: {actor.get('description', '')[:100]}...")

# Test the scorer directly
print(f"\n🧪 DIRECT SCORER TEST:")
from core.scorer import ThreatScorer

scorer = ThreatScorer()
mitre_boost = scorer._calculate_mitre_threat_boost(profile.mitre_intelligence)
print(f"   MITRE Boost: {mitre_boost}")
print(f"   Expected: 85 (for Iran nation-state)")

# Check if whitelisted
if 'abuseipdb' in profile.sources:
    abuseipdb_data = profile.sources.get('abuseipdb', {})
    is_whitelisted = abuseipdb_data.get('isWhitelisted', False)
    print(f"\n⚠️  Is Whitelisted: {is_whitelisted}")
    if is_whitelisted:
        print("   ❌ This is the problem! Whitelisted IPs are capped at score 20")

print("\n" + "="*60)
