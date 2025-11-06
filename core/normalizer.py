"""
Data Normalizer
Consolidates and normalizes data from multiple threat intelligence sources
"""
from typing import Dict, List
from models.threat_profile import ThreatProfile
from utils.helpers import normalize_category

class DataNormalizer:
    """
    Normalizes threat intelligence data from multiple sources into a unified format
    """
    
    def normalize_abuseipdb(self, profile: ThreatProfile, data: Dict):
        """
        Normalize AbuseIPDB data into threat profile
        
        Args:
            profile: ThreatProfile to update
            data: Parsed AbuseIPDB data
        """
        if not data:
            return
        
        # Add source data
        profile.add_source_data('abuseipdb', data.get('raw_data', {}))
        
        # Update confidence score
        confidence = data.get('confidence_score', 0)
        profile.source_scores['abuseipdb'] = confidence
        
        # Update report count
        profile.reports_count += data.get('total_reports', 0)
        
        # Update last reported
        if data.get('last_reported'):
            profile.last_reported = data['last_reported']
        
        # Add categories
        for category in data.get('categories', []):
            profile.add_category(normalize_category(category))
        
        # Update network info
        if data.get('isp'):
            profile.set_network_info(isp=data['isp'])
        
        if data.get('domain'):
            profile.set_network_info(organization=data['domain'])
        
        # Update geolocation
        if data.get('country_code'):
            profile.set_geolocation(country_code=data['country_code'])
    
    def normalize_virustotal(self, profile: ThreatProfile, data: Dict):
        """
        Normalize VirusTotal data into threat profile
        
        Args:
            profile: ThreatProfile to update
            data: Parsed VirusTotal data
        """
        if not data:
            return
        
        # Add source data
        profile.add_source_data('virustotal', data.get('raw_data', {}))
        
        # Calculate score based on detection rate
        detection_rate = data.get('detection_rate', 0)
        profile.source_scores['virustotal'] = detection_rate
        
        # Add categories
        for category in data.get('categories', []):
            profile.add_category(normalize_category(category))
        
        # Update network info
        if data.get('asn'):
            profile.set_network_info(asn=data['asn'])
        
        if data.get('as_owner'):
            profile.set_network_info(organization=data['as_owner'])
        
        # Update geolocation
        if data.get('country'):
            profile.set_geolocation(country=data['country'])
    
    def normalize_ipapi(self, profile: ThreatProfile, data: Dict):
        """
        Normalize IP-API data into threat profile
        
        Args:
            profile: ThreatProfile to update
            data: Parsed IP-API data
        """
        if not data:
            return
        
        # Add source data
        profile.add_source_data('ipapi', data.get('raw_data', {}))
        
        # Calculate score based on threat indicators
        threat_score = 0
        if data.get('is_proxy'):
            threat_score += 30
        if data.get('is_hosting'):
            threat_score += 10
        
        profile.source_scores['ipapi'] = min(threat_score, 100)
        
        # Update network info
        profile.set_network_info(
            is_proxy=data.get('is_proxy', False),
            is_hosting=data.get('is_hosting', False),
            isp=data.get('isp'),
            organization=data.get('organization'),
            asn=data.get('asn')
        )
        
        # Update geolocation
        profile.set_geolocation(
            country=data.get('country'),
            country_code=data.get('country_code'),
            city=data.get('city'),
            region=data.get('region'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            timezone=data.get('timezone')
        )
        
        # Add categories based on flags
        if data.get('is_proxy'):
            profile.add_category('Proxy/VPN')
        if data.get('is_hosting'):
            profile.add_category('Hosting Provider')
    
    def normalize_ipgeolocation(self, profile: ThreatProfile, data: Dict):
        """
        Normalize IPGeolocation data into threat profile
        
        Args:
            profile: ThreatProfile to update
            data: Parsed IPGeolocation data
        """
        if not data:
            return
        
        # Add source data
        profile.add_source_data('ipgeolocation', data.get('raw_data', {}))
        
        # Calculate score based on threat indicators
        threat_score = 0
        if data.get('is_proxy'):
            threat_score += 30
        if data.get('is_tor'):
            threat_score += 40
        if data.get('is_known_attacker'):
            threat_score += 80
        if data.get('is_anonymous'):
            threat_score += 20
        
        # Use their threat score if available
        if data.get('threat_score'):
            threat_score = max(threat_score, data['threat_score'])
        
        profile.source_scores['ipgeolocation'] = min(threat_score, 100)
        
        # Update network info
        profile.set_network_info(
            is_proxy=data.get('is_proxy', False),
            is_tor=data.get('is_tor', False),
            isp=data.get('isp'),
            organization=data.get('organization'),
            asn=data.get('asn')
        )
        
        # Update geolocation
        profile.set_geolocation(
            country=data.get('country'),
            country_code=data.get('country_code'),
            city=data.get('city'),
            region=data.get('region'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            timezone=data.get('timezone')
        )
        
        # Add categories based on flags
        if data.get('is_proxy'):
            profile.add_category('Proxy/VPN')
        if data.get('is_tor'):
            profile.add_category('Tor')
        if data.get('is_known_attacker'):
            profile.add_category('Known Attacker')
    
    def consolidate(self, profile: ThreatProfile, api_responses: Dict) -> ThreatProfile:
        """
        Consolidate all API responses into a unified threat profile
        
        Args:
            profile: ThreatProfile to update
            api_responses: Dictionary of parsed API responses
            
        Returns:
            Updated ThreatProfile
        """
        # Normalize each source
        if 'abuseipdb' in api_responses:
            self.normalize_abuseipdb(profile, api_responses['abuseipdb'])
        
        if 'virustotal' in api_responses:
            self.normalize_virustotal(profile, api_responses['virustotal'])
        
        if 'ipapi' in api_responses:
            self.normalize_ipapi(profile, api_responses['ipapi'])
        
        return profile
