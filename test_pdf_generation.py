"""
Test PDF generation for different IP types
"""
from core.correlator import ThreatCorrelator
from reports.pdf_generator import PDFReportGenerator
from config import Config
import json

test_ips = {
    '8.8.4.4': 'Google DNS (Whitelisted - should NOT show MITRE section)',
    '45.142.212.61': 'APT Groups (Should show MITRE with HIGH/CRITICAL confidence)',
    '103.56.115.6': 'Malicious Botnet (Should show MITRE if has malware/C2)',
}

print("="*80)
print("Testing PDF MITRE Section Generation")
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
pdf_gen = PDFReportGenerator()

for ip, description in test_ips.items():
    print(f"\n{'='*80}")
    print(f"Testing: {description}")
    print(f"IP: {ip}")
    print(f"{'='*80}")
    
    # Analyze IP
    profile = correlator.analyze_ip(ip, use_cache=False)
    
    # Convert to dict for PDF
    profile_dict = {
        'ip_address': profile.ip_address,
        'timestamp': profile.timestamp,
        'threat_score': profile.threat_score,
        'risk_level': profile.risk_level,
        'confidence': profile.confidence,
        'categories': profile.categories,
        'geolocation': profile.geolocation,
        'network_info': profile.network_info,
        'source_scores': profile.source_scores,
        'sources': profile.sources,
        'mitre_intelligence': profile.mitre_intelligence,
        'reports_count': profile.reports_count,
        'last_reported': profile.last_reported,
    }
    
    # Check MITRE intelligence
    mitre = profile.mitre_intelligence
    has_real_threats = (
        len(mitre.get('threat_actors', [])) > 0 or
        mitre.get('is_c2_server', False) or
        mitre.get('is_botnet', False) or
        len(mitre.get('malware_families', [])) > 0
    )
    
    print(f"\n📊 Threat Profile:")
    print(f"   Score: {profile.threat_score}")
    print(f"   Risk: {profile.risk_level.upper()}")
    
    print(f"\n🎯 MITRE Intelligence:")
    print(f"   Found: {mitre.get('found', False)}")
    print(f"   APT Groups: {len(mitre.get('threat_actors', []))}")
    print(f"   OTX Pulses: {mitre.get('otx_pulse_count', 0)}")
    print(f"   Malware Families: {len(mitre.get('malware_families', []))}")
    print(f"   Is C2: {mitre.get('is_c2_server', False)}")
    print(f"   Is Botnet: {mitre.get('is_botnet', False)}")
    print(f"   Correlator Confidence: {mitre.get('confidence', 'NONE')}")
    
    print(f"\n📄 PDF Generation:")
    print(f"   Has Real Threats: {has_real_threats}")
    print(f"   Will Show MITRE Section: {'YES' if (mitre.get('found') and has_real_threats) else 'NO'}")
    
    if has_real_threats and len(mitre.get('threat_actors', [])) > 0:
        # Calculate PDF confidence level
        threat_actors = mitre.get('threat_actors', [])
        if len(threat_actors) >= 2 or mitre.get('is_c2_server'):
            pdf_confidence = 'CRITICAL'
        else:
            pdf_confidence = 'HIGH'
        print(f"   PDF Confidence Level: {pdf_confidence}")
    
    # Generate PDF
    try:
        pdf_buffer = pdf_gen.generate_report(profile_dict)
        print(f"   ✅ PDF Generated Successfully")
        
        # Save to file for manual inspection
        filename = f"test_report_{ip.replace('.', '_')}.pdf"
        with open(filename, 'wb') as f:
            f.write(pdf_buffer.getvalue())
        print(f"   📁 Saved to: {filename}")
        
    except Exception as e:
        print(f"   ❌ PDF Generation Failed: {e}")

print(f"\n{'='*80}")
print("✅ Test Complete - Check generated PDFs")
print("="*80)
