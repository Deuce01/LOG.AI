"""
AI Risk Analyst Service
Integrates with LLM APIs to provide risk analysis and recommendations
"""

import openai
from datetime import datetime
import json

class AIAnalyst:
    def __init__(self, api_key):
        """Initialize AI analyst with API key"""
        self.api_key = api_key
        openai.api_key = api_key
    
    def analyze_shipment_risk(self, shipment):
        """
        Analyze shipment risk using AI and provide recommendations
        
        Args:
            shipment: Shipment model instance
            
        Returns:
            dict: Analysis results with summary, impact, and recommendations
        """
        try:
            # Construct the prompt
            prompt = self._build_analysis_prompt(shipment)
            
            # Call OpenAI API
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a senior logistics risk analyst with 15+ years of experience in supply chain management. Provide concise, actionable advice."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=500,
                temperature=0.3
            )
            
            # Parse the response
            ai_response = response.choices[0].message.content.strip()
            
            # Structure the response
            analysis_result = self._parse_ai_response(ai_response, shipment)
            
            return analysis_result
            
        except Exception as e:
            # Fallback response if AI fails
            return self._get_fallback_analysis(shipment, str(e))
    
    def _build_analysis_prompt(self, shipment):
        """Build the prompt for AI analysis"""
        
        # Get shipment details
        origin = shipment.origin_port
        destination = shipment.destination_port
        risk_reason = shipment.risk_reason or "Unknown risk factors"
        risk_score = shipment.risk_score
        eta = shipment.eta.strftime("%Y-%m-%d") if shipment.eta else "Unknown"
        cargo_type = shipment.cargo_type or "General cargo"
        
        prompt = f"""
        SHIPMENT RISK ANALYSIS REQUEST
        
        Shipment Details:
        - Route: {origin} → {destination}
        - ETA: {eta}
        - Cargo: {cargo_type}
        - Risk Score: {risk_score}/100
        - Risk Factors: {risk_reason}
        
        As a senior logistics analyst, provide a brief analysis in exactly this format:
        
        SUMMARY: [2-3 sentences about the current situation]
        
        IMPACT: [Specific impact prediction, e.g., "2-3 day delay expected" or "15% chance of 1-week delay"]
        
        ACTION: [One specific action the business owner should take immediately]
        
        Keep each section concise and actionable. Focus on practical business impact.
        """
        
        return prompt
    
    def _parse_ai_response(self, ai_response, shipment):
        """Parse AI response into structured format"""
        
        # Initialize default values
        summary = ""
        impact = ""
        action = ""
        
        # Parse the response by sections
        lines = ai_response.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if line.startswith('SUMMARY:'):
                current_section = 'summary'
                summary = line.replace('SUMMARY:', '').strip()
            elif line.startswith('IMPACT:'):
                current_section = 'impact'
                impact = line.replace('IMPACT:', '').strip()
            elif line.startswith('ACTION:'):
                current_section = 'action'
                action = line.replace('ACTION:', '').strip()
            elif line and current_section:
                # Continue previous section
                if current_section == 'summary':
                    summary += ' ' + line
                elif current_section == 'impact':
                    impact += ' ' + line
                elif current_section == 'action':
                    action += ' ' + line
        
        return {
            'summary': summary or "Risk analysis completed",
            'impact': impact or "Impact assessment pending",
            'recommended_action': action or "Monitor situation closely",
            'confidence_level': self._calculate_confidence(shipment.risk_score),
            'timestamp': datetime.utcnow().isoformat(),
            'shipment_id': shipment.id,
            'risk_score': shipment.risk_score,
            'ai_model': 'gpt-3.5-turbo'
        }
    
    def _calculate_confidence(self, risk_score):
        """Calculate confidence level based on risk score"""
        if risk_score >= 80:
            return "High"
        elif risk_score >= 60:
            return "Medium"
        else:
            return "Low"
    
    def _get_fallback_analysis(self, shipment, error_msg):
        """Provide fallback analysis if AI fails"""
        
        # Basic analysis based on risk score
        if shipment.risk_score >= 80:
            summary = "High-risk shipment requiring immediate attention due to significant disruption factors."
            impact = "Potential delay of 3-7 days with possible additional costs."
            action = "Contact carrier immediately and prepare contingency plans."
        elif shipment.risk_score >= 60:
            summary = "Moderate risk detected with potential for delays or complications."
            impact = "Possible delay of 1-3 days, monitor situation closely."
            action = "Check with carrier for updates and inform customers of potential delays."
        else:
            summary = "Low to moderate risk factors identified for this shipment."
            impact = "Minor delays possible, situation manageable."
            action = "Continue normal monitoring procedures."
        
        return {
            'summary': summary,
            'impact': impact,
            'recommended_action': action,
            'confidence_level': 'Medium',
            'timestamp': datetime.utcnow().isoformat(),
            'shipment_id': shipment.id,
            'risk_score': shipment.risk_score,
            'ai_model': 'fallback',
            'note': f'AI analysis unavailable: {error_msg}'
        }