from core.correlator import ThreatCorrelator
from config import Config
import json

ip = "45.142.212.61"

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

print(f"IP: {ip}")
print(f"Score: {profile.threat_score}")
print(f"Risk: {profile.risk_level}")
print(f"\nMITRE Intelligence:")
print(json.dumps(profile.mitre_intelligence, indent=2))
