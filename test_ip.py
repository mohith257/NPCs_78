"""
Quick test for 103.36.115.6 to verify if it's malicious
"""
import json
from core.correlator import ThreatCorrelator
from config import Config

ip = "8.8.4.4"  # Google Secondary DNS

print("="*60)
print(f"Analyzing {ip}")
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
profile = correlator.analyze_ip(ip, use_cache=False)

print(f"\n📊 RESULTS:")
print(f"   Threat Score: {profile.threat_score}")
print(f"   Risk Level: {profile.risk_level}")
print(f"   Location: {profile.geolocation.get('country', 'Unknown')}")

print(f"\n📈 SOURCE SCORES:")
for source, score in profile.source_scores.items():
    print(f"   {source}: {score}")

print(f"\n🔍 ABUSEIPDB DATA:")
if 'abuseipdb' in profile.sources:
    abuse_data = profile.sources['abuseipdb'].get('data', {})
    print(f"   Confidence Score: {abuse_data.get('abuseConfidenceScore', 0)}")
    print(f"   Total Reports: {abuse_data.get('totalReports', 0)}")
    print(f"   Last Reported: {abuse_data.get('lastReportedAt', 'Never')}")
    print(f"   Is Whitelisted: {abuse_data.get('isWhitelisted', False)}")

print(f"\n🎯 MITRE INTELLIGENCE:")
mitre = profile.mitre_intelligence
print(f"   Found: {mitre.get('found', False)}")
print(f"   OTX Pulses: {mitre.get('otx_pulse_count', 0)}")
print(f"   APT Groups: {len(mitre.get('threat_actors', []))}")
print(f"   Confidence: {mitre.get('confidence', 'NONE')}")

if mitre.get('threat_actors'):
    print(f"\n🔥 THREAT ACTORS:")
    for actor in mitre['threat_actors']:
        print(f"   • {actor.get('name')} - {actor.get('attribution', 'Unknown')}")

print(f"\n📋 CATEGORIES:")
print(f"   {profile.categories if profile.categories else 'None'}")

print("\n" + "="*60)
