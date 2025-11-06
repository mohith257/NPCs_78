"""
Threat Scoring Engine
Calculates weighted threat scores from multiple intelligence sources
"""
from typing import Dict
from models.threat_profile import ThreatProfile

class ThreatScorer:
    """
    Calculates comprehensive threat scores using weighted algorithms
    """
    
    # Default scoring weights (can be configured)
    DEFAULT_WEIGHTS = {
        'abuseipdb': 0.30,
        'virustotal': 0.25,
        'ipgeolocation': 0.20,
        'greynoise': 0.15,
        'shodan': 0.10
    }
    
    def __init__(self, weights: Dict[str, float] = None):
        """
        Initialize threat scorer
        
        Args:
            weights: Custom scoring weights (optional)
        """
        self.weights = weights or self.DEFAULT_WEIGHTS
    
    def calculate_threat_score(self, profile: ThreatProfile) -> float:
        """
        Calculate weighted threat score from all sources
        
        Args:
            profile: ThreatProfile with source scores
            
        Returns:
            float: Final threat score (0-100)
        """
        total_score = 0
        total_weight = 0
        
        # Calculate weighted average
        for source, weight in self.weights.items():
            if source in profile.source_scores:
                score = profile.source_scores[source]
                total_score += score * weight
                total_weight += weight
        
        # If we have any scores, calculate weighted average
        if total_weight > 0:
            final_score = total_score / total_weight
        else:
            final_score = 0
        
        # Apply category-based modifiers
        final_score = self._apply_category_modifiers(final_score, profile.categories)
        
        # Apply network-based modifiers
        final_score = self._apply_network_modifiers(final_score, profile.network_info)
        
        # Ensure score is within 0-100 range
        return max(0, min(100, final_score))
    
    def _apply_category_modifiers(self, score: float, categories: list) -> float:
        """
        Apply modifiers based on threat categories
        
        Args:
            score: Current threat score
            categories: List of threat categories
            
        Returns:
            Modified threat score
        """
        # High-risk category modifiers
        high_risk_categories = {
            'C2': 15,
            'Botnet': 15,
            'Ransomware': 20,
            'Known Attacker': 15,
            'Malware': 10,
            'Phishing': 10
        }
        
        # Medium-risk category modifiers
        medium_risk_categories = {
            'Spam': 5,
            'Brute Force': 8,
            'Scanner': 5,
            'DDoS': 10
        }
        
        # Apply modifiers
        for category in categories:
            if category in high_risk_categories:
                score += high_risk_categories[category]
            elif category in medium_risk_categories:
                score += medium_risk_categories[category]
        
        return score
    
    def _apply_network_modifiers(self, score: float, network_info: Dict) -> float:
        """
        Apply modifiers based on network characteristics
        
        Args:
            score: Current threat score
            network_info: Network information dictionary
            
        Returns:
            Modified threat score
        """
        # Tor exit nodes are high risk
        if network_info.get('is_tor'):
            score += 15
        
        # Proxies/VPNs increase anonymity risk
        if network_info.get('is_proxy') or network_info.get('is_vpn'):
            score += 10
        
        # Known hosting providers might indicate infrastructure
        if network_info.get('is_hosting'):
            score += 5
        
        return score
    
    def calculate_confidence(self, profile: ThreatProfile) -> float:
        """
        Calculate confidence level based on source agreement
        
        Args:
            profile: ThreatProfile with source scores
            
        Returns:
            float: Confidence score (0-100)
        """
        scores = list(profile.source_scores.values())
        
        if len(scores) < 2:
            # Low confidence with only one source
            return 30
        
        # Calculate variance in scores
        avg_score = sum(scores) / len(scores)
        variance = sum((s - avg_score) ** 2 for s in scores) / len(scores)
        
        # Lower variance = higher confidence
        # High variance = sources disagree
        if variance < 100:
            confidence = 90
        elif variance < 400:
            confidence = 70
        elif variance < 900:
            confidence = 50
        else:
            confidence = 30
        
        # Increase confidence with more sources
        source_bonus = min((len(scores) - 1) * 5, 20)
        confidence += source_bonus
        
        return min(100, confidence)
    
    def score_profile(self, profile: ThreatProfile):
        """
        Calculate all scores and update the profile
        
        Args:
            profile: ThreatProfile to score
        """
        # Calculate threat score
        profile.threat_score = self.calculate_threat_score(profile)
        
        # Calculate confidence
        profile.confidence = self.calculate_confidence(profile)
        
        # Determine risk level
        profile.calculate_risk_level()
