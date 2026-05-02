# gemini_handler.py
from gemini_client import GeminiAPIClient
from config import GEMINI_MODEL
import json
import re

class GeminiMedicalAnalyzer:
    """Main medical analyzer - uses Groq client"""
    
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("API key is required")
        self.client = GeminiAPIClient(api_key, GEMINI_MODEL)
    
    def _get_system_prompt(self):
        """Strict system prompt for medical analysis"""
        return """You are a medical expert AI. Analyze the medical information STRICTLY and return ONLY valid JSON.

🚨 CRITICAL RULES:
1. Return ONLY valid JSON - NO explanations, NO markdown, NO extra text
2. Start DIRECTLY with { and end with }
3. Be STRICT and ACCURATE in medical assessment
4. For NORMAL reports: status="NORMAL", urgency="LOW"
5. For ABNORMAL reports: status="ABNORMAL", urgency based on severity
6. If uncertain: status="INCONCLUSIVE", urgency="UNKNOWN"

Required JSON structure (STRICT):
{
  "status": "NORMAL|ABNORMAL|INCONCLUSIVE",
  "accuracy": 85,
  "urgency": "LOW|MEDIUM|HIGH|CRITICAL|UNKNOWN",
  "full_analysis": "Detailed medical analysis in 2-3 sentences",
  "recommendations": {
    "immediate": ["action1", "action2"],
    "short_term": ["action1"],
    "long_term": ["action1"],
    "specialist": "Doctor specialty or None",
    "tests": ["test1", "test2"],
    "medication": "Medicine recommendation or None",
    "hospitalization": "Required|Not Required|Unknown",
    "home_care": ["care1", "care2"]
  }
}

Remember: ONLY JSON, NOTHING ELSE!"""
    
    def analyze_with_accuracy(self, image=None, report_text=None, analysis_type="auto"):
        """Main analysis method with strict prompts"""
        try:
            # Determine analysis type
            if analysis_type == "auto":
                if image and report_text:
                    analysis_type = "both"
                elif image:
                    analysis_type = "image"
                elif report_text:
                    analysis_type = "text"
                else:
                    return self._error_response("No input provided")
            
            system_prompt = self._get_system_prompt()
            
            # Build detailed prompts based on type
            if analysis_type == "text":
                prompt = f"""{system_prompt}

MEDICAL REPORT TEXT TO ANALYZE:
{report_text}

Analyze the above medical text and return ONLY JSON."""
                result_text = self.client.call_for_text(prompt)
                
            elif analysis_type == "image":
                prompt = f"""{system_prompt}

MEDICAL IMAGE ANALYSIS REQUIRED:
Analyze this medical image (X-ray, MRI, CT scan, or medical report photo).
Look for:
- Abnormalities or irregularities
- Critical findings
- Normal anatomical structures
- Urgent conditions

Return ONLY JSON with your medical analysis."""
                result_text = self.client.call_for_image(prompt, image)
                
            elif analysis_type == "both":
                prompt = f"""{system_prompt}

MEDICAL REPORT TEXT:
{report_text}

MEDICAL IMAGE: Provided for analysis

Combine both text and image findings.
Cross-validate information from both sources.
Return ONLY JSON with integrated analysis."""
                result_text = self.client.call_for_both(prompt, image)
            else:
                return self._error_response("Invalid analysis type")
            
            # Parse and validate JSON
            return self._parse_response(result_text)
            
        except Exception as e:
            return self._error_response(str(e))
    
    def quick_analyze(self, image=None, report_text=None):
        """Quick analysis with strict JSON output"""
        try:
            medical_data = report_text or "Medical analysis requested"
            
            prompt = f"""You are a medical triage AI. Analyze QUICKLY and return ONLY JSON.

Medical info: {medical_data}

STRICT RULES:
- status: "NORMAL" (no issues), "ABNORMAL" (issues found), or "INCONCLUSIVE" (unsure)
- accuracy: 0-100 (confidence level)
- urgency: "LOW" (routine), "MEDIUM" (needs attention), "HIGH" (urgent), "CRITICAL" (emergency), "UNKNOWN"
- reason: One short sentence (max 15 words)
- recommendation: One short action (max 15 words)

Return ONLY this JSON format (no other text):
{{
  "status": "NORMAL|ABNORMAL|INCONCLUSIVE",
  "accuracy": 85,
  "urgency": "LOW|MEDIUM|HIGH|CRITICAL|UNKNOWN",
  "reason": "Brief reason for assessment",
  "recommendation": "Specific action to take"
}}"""
            
            result_text = self.client.call_for_text(prompt)
            
            # Extract JSON
            json_match = re.search(r'\{.*\}', result_text, re.DOTALL)
            if json_match:
                try:
                    data = json.loads(json_match.group())
                    # Validate required fields
                    required = ['status', 'accuracy', 'urgency', 'reason', 'recommendation']
                    for field in required:
                        if field not in data:
                            data[field] = 'UNKNOWN' if field != 'accuracy' else 0
                    return data
                except:
                    pass
            
            # Fallback
            return {
                'status': 'INCONCLUSIVE',
                'accuracy': 50,
                'urgency': 'UNKNOWN',
                'reason': 'Unable to analyze properly',
                'recommendation': 'Consult a doctor for proper evaluation'
            }
                
        except Exception as e:
            return {
                'status': 'INCONCLUSIVE',
                'accuracy': 0,
                'urgency': 'UNKNOWN',
                'reason': f'Error: {str(e)[:100]}',
                'recommendation': 'Please try again or consult doctor'
            }
    
    def _parse_response(self, result_text):
        """Parse and validate JSON response"""
        # Clean response - remove markdown and extra text
        cleaned = re.sub(r'```json\s*', '', result_text)
        cleaned = re.sub(r'```\s*', '', cleaned)
        
        # Find JSON
        json_match = re.search(r'\{.*\}', cleaned, re.DOTALL)
        
        if json_match:
            try:
                data = json.loads(json_match.group())
                
                # Validate and ensure all fields exist
                return {
                    'status': self._validate_status(data.get('status', 'INCONCLUSIVE')),
                    'accuracy': self._validate_accuracy(data.get('accuracy', 50)),
                    'urgency': self._validate_urgency(data.get('urgency', 'UNKNOWN')),
                    'full_analysis': data.get('full_analysis', result_text[:500]),
                    'recommendations': {
                        'immediate': data.get('recommendations', {}).get('immediate', ['Consult doctor']),
                        'short_term': data.get('recommendations', {}).get('short_term', ['Monitor symptoms']),
                        'long_term': data.get('recommendations', {}).get('long_term', []),
                        'specialist': data.get('recommendations', {}).get('specialist', 'General Physician'),
                        'tests': data.get('recommendations', {}).get('tests', ['As needed']),
                        'medication': data.get('recommendations', {}).get('medication', 'Consult doctor'),
                        'hospitalization': data.get('recommendations', {}).get('hospitalization', 'Unknown'),
                        'home_care': data.get('recommendations', {}).get('home_care', ['Rest', 'Hydration'])
                    }
                }
            except:
                pass
        
        # Default response if parsing fails
        return {
            'status': 'INCONCLUSIVE',
            'accuracy': 50,
            'urgency': 'UNKNOWN',
            'full_analysis': result_text[:500] if result_text else "Analysis completed but JSON format invalid",
            'recommendations': {
                'immediate': ['Review analysis manually', 'Consult healthcare provider'],
                'short_term': ['Monitor symptoms', 'Follow up if condition worsens'],
                'long_term': ['Maintain healthy lifestyle'],
                'specialist': 'General Physician',
                'tests': ['Complete medical evaluation'],
                'medication': 'As prescribed by doctor',
                'hospitalization': 'Not required currently',
                'home_care': ['Rest', 'Stay hydrated', 'Monitor vital signs']
            }
        }
    
    def _validate_status(self, status):
        """Validate status field"""
        valid = ['NORMAL', 'ABNORMAL', 'INCONCLUSIVE']
        return status if status in valid else 'INCONCLUSIVE'
    
    def _validate_accuracy(self, accuracy):
        """Validate accuracy is between 0-100"""
        try:
            acc = int(accuracy)
            return max(0, min(100, acc))
        except:
            return 50
    
    def _validate_urgency(self, urgency):
        """Validate urgency field"""
        valid = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL', 'UNKNOWN']
        return urgency if urgency in valid else 'UNKNOWN'
    
    def _error_response(self, error_message):
        """Error response structure"""
        return {
            'status': 'INCONCLUSIVE',
            'accuracy': 0,
            'urgency': 'UNKNOWN',
            'full_analysis': f"Analysis Error: {error_message}",
            'recommendations': {
                'immediate': ['Check API configuration', 'Verify API key', 'Try again'],
                'short_term': ['Consult a doctor in person'],
                'long_term': [],
                'specialist': 'General Physician',
                'tests': ['Basic health checkup'],
                'medication': 'Consult doctor',
                'hospitalization': 'Unknown',
                'home_care': ['Monitor symptoms', 'Seek medical advice if condition worsens']
            }
        }