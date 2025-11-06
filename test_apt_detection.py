"""
Test APT Detection for 45.142.212.61
"""
import json
from core.correlator import ThreatCorrelator
from config import Config

print("="*60)
print("Testing APT Detection for 45.142.212.61")
print("="*60)

config = Config()
# Convert Config object to dict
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
print("\n🔍 Analyzing 45.142.212.61...")
profile = correlator.analyze_ip('45.142.212.61')

print(f"\n📊 RESULTS:")
print(f"   Threat Score: {profile.threat_score}")
print(f"   Risk Level: {profile.risk_level}")
print(f"   MITRE Found: {profile.mitre_intelligence.get('found', False)}")

# Check for APT groups
threat_actors = profile.mitre_intelligence.get('threat_actors', [])
if threat_actors:
    print(f"\n🎯 APT GROUPS DETECTED ({len(threat_actors)}):")
    for actor in threat_actors:
        print(f"   • {actor.get('name', 'Unknown')} ({actor.get('mitre_id', 'N/A')})")
        print(f"     Attribution: {actor.get('attribution', 'Unknown')}")
        print(f"     Aliases: {', '.join(actor.get('aliases', [])[:3])}")
else:
    print("\n⚠️  NO APT GROUPS DETECTED")

# Show OTX data
otx_data = profile.mitre_intelligence.get('raw_sources', {}).get('alienvault_otx', {})
print(f"\n📡 AlienVault OTX:")
print(f"   Pulse Count: {otx_data.get('pulse_count', 0)}")
print(f"   Threat Groups Found: {otx_data.get('threat_groups', [])}")
print(f"   Has APT Link: {otx_data.get('has_apt_link', False)}")

# Show sample pulses
print(f"\n📋 Sample Threat Pulses:")
for pulse in otx_data.get('pulses_sample', [])[:3]:
    print(f"   • {pulse.get('name', 'Unknown')}")
    print(f"     Tags: {', '.join(pulse.get('tags', [])[:5])}")

print("\n" + "="*60)
print("✅ Test Complete")
print("="*60)
