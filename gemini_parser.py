# gemini_parser.py
# Only parses API responses - no API calls

import re

class GeminiResponseParser:
    """Pure parser - extracts data from Gemini responses"""
    
    @staticmethod
    def extract_accuracy(text):
        """Extract accuracy percentage from analysis text"""
        patterns = [
            r'ACCURACY:\s*(\d+)%',
            r'Accuracy:\s*(\d+)%',
            r'(\d+)%\s*accuracy',
            r'Overall Accuracy:\s*(\d+)%',
            r'FINAL WEIGHTED ACCURACY:\s*(\d+)%'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return int(match.group(1))
        return 65  # Default
    
    @staticmethod
    def extract_status(text):
        """Extract POSITIVE/NEGATIVE/INCONCLUSIVE"""
        text_upper = text.upper()
        if "POSITIVE" in text_upper:
            return "POSITIVE"
        elif "NEGATIVE" in text_upper:
            return "NEGATIVE"
        return "INCONCLUSIVE"
    
    @staticmethod
    def extract_urgency(text):
        """Extract urgency level"""
        text_upper = text.upper()
        if "EMERGENCY" in text_upper:
            return "EMERGENCY"
        elif "URGENT" in text_upper:
            return "URGENT"
        elif "ROUTINE" in text_upper:
            return "ROUTINE"
        elif "MONITOR" in text_upper:
            return "MONITOR"
        return "ROUTINE"
    
    @staticmethod
    def extract_recommendations(text):
        """Extract recommendations from analysis text"""
        recommendations = {
            'immediate': [],
            'short_term': [],
            'long_term': [],
            'specialist': None,
            'tests': [],
            'medication': None,
            'hospitalization': None,
            'home_care': []
        }
        
        lines = text.split('\n')
        current_section = None
        
        for line in lines:
            line_lower = line.lower()
            
            if 'immediate' in line_lower and ('action' in line_lower or ':' in line):
                current_section = 'immediate'
            elif 'short-term' in line_lower or 'short term' in line_lower:
                current_section = 'short_term'
            elif 'long-term' in line_lower or 'long term' in line_lower:
                current_section = 'long_term'
            elif 'specialist' in line_lower:
                current_section = 'specialist'
                if ':' in line:
                    recommendations['specialist'] = line.split(':', 1)[1].strip()
            elif 'test' in line_lower or 'diagnostic' in line_lower:
                current_section = 'tests'
            elif 'medication' in line_lower:
                current_section = 'medication'
            elif 'hospitalization' in line_lower:
                current_section = 'hospitalization'
            elif 'home care' in line_lower or 'homecare' in line_lower:
                current_section = 'home_care'
            elif line.strip().startswith(('•', '-', '*')):
                bullet_text = line.strip()[1:].strip()
                if bullet_text and current_section:
                    if isinstance(recommendations[current_section], list):
                        recommendations[current_section].append(bullet_text)
                    elif current_section == 'specialist' and not recommendations['specialist']:
                        recommendations['specialist'] = bullet_text
                    elif current_section == 'medication' and not recommendations['medication']:
                        recommendations['medication'] = bullet_text
                    elif current_section == 'hospitalization' and not recommendations['hospitalization']:
                        recommendations['hospitalization'] = bullet_text
        
        return recommendations
    
    @staticmethod
    def parse_quick_response(text):
        """Parse quick analysis response"""
        lines = text.strip().split('\n')
        result = {
            'status': 'INCONCLUSIVE',
            'accuracy': 50,
            'reason': 'Unable to parse',
            'recommendation': 'Consult a doctor',
            'urgency': 'Routine'
        }
        
        for line in lines:
            if line.startswith('STATUS:'):
                result['status'] = line.replace('STATUS:', '').strip()
            elif line.startswith('ACCURACY:'):
                acc_text = line.replace('ACCURACY:', '').strip()
                match = re.search(r'\d+', acc_text)
                result['accuracy'] = int(match.group()) if match else 50
            elif line.startswith('REASON:'):
                result['reason'] = line.replace('REASON:', '').strip()
            elif line.startswith('RECOMMENDATION:'):
                result['recommendation'] = line.replace('RECOMMENDATION:', '').strip()
            elif line.startswith('URGENCY:'):
                result['urgency'] = line.replace('URGENCY:', '').strip()
        
        return result