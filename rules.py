"""
Rule-Based Triage Engine for Smart Triage AI
Classifies health urgency based on medical rules and patient inputs
"""


class TriageEngine:
    """
    Rule-based medical triage system
    Classifies urgency level: Low, Medium, or High
    """
    
    # Urgency thresholds and rules
    HIGH_URGENCY_CONDITIONS = [
        'difficulty_breathing',
        'high_blood_pressure',
        'fever_high_age',
        'chest_pain'
    ]
    
    MEDIUM_URGENCY_CONDITIONS = [
        'fever_present',
        'fatigue_present',
        'persistent_cough'
    ]
    
    def __init__(self):
        self.urgency_level = None
        self.explanations = []
        self.recommended_action = None
    
    def assess_triage(self, symptoms_dict):
        """
        Main triage assessment function
        
        Args:
            symptoms_dict: Dictionary containing:
                - age: int
                - fever: bool
                - cough: bool
                - fatigue: bool
                - difficulty_breathing: bool
                - chest_pain: bool
                - blood_pressure: str ('Low', 'Normal', 'High')
                
        Returns:
            Dictionary with:
                - urgency: str ('Low', 'Medium', 'High')
                - explanation: list of reasons
                - recommended_action: str
        """
        
        self.explanations = []
        self.urgency_level = 'Low'
        
        # Extract inputs
        age = symptoms_dict.get('age', 0)
        fever = symptoms_dict.get('fever', False)
        cough = symptoms_dict.get('cough', False)
        fatigue = symptoms_dict.get('fatigue', False)
        difficulty_breathing = symptoms_dict.get('difficulty_breathing', False)
        chest_pain = symptoms_dict.get('chest_pain', False)
        blood_pressure = symptoms_dict.get('blood_pressure', 'Normal')
        
        # HIGH URGENCY RULES
        if difficulty_breathing:
            self.urgency_level = 'High'
            self.explanations.append("✓ Difficulty breathing detected - requires immediate medical attention")
        
        if fever and age > 45:
            self.urgency_level = 'High'
            self.explanations.append(f"✓ Fever combined with age {age} (>45) - higher risk category")
        
        if blood_pressure == 'High':
            self.urgency_level = 'High'
            self.explanations.append("✓ High blood pressure detected - requires medical consultation")
        
        if chest_pain:
            self.urgency_level = 'High'
            self.explanations.append("✓ Chest pain reported - serious symptom requiring immediate evaluation")
        
        # MEDIUM URGENCY RULES (only if not already High)
        if self.urgency_level != 'High':
            if fever:
                self.urgency_level = 'Medium'
                self.explanations.append("✓ Fever present - monitor symptoms and consider medical consultation")
            
            elif fatigue:
                self.urgency_level = 'Medium'
                self.explanations.append("✓ Fatigue reported - could indicate infection or other conditions")
            
            if cough and self.urgency_level == 'Low':
                self.urgency_level = 'Medium'
                self.explanations.append("✓ Persistent cough detected - warrants medical attention")
        
        # Set recommended action based on urgency
        if self.urgency_level == 'High':
            self.recommended_action = "🚨 SEEK IMMEDIATE MEDICAL ATTENTION - Call emergency services if symptoms worsen"
        elif self.urgency_level == 'Medium':
            self.recommended_action = "⚠️  Schedule a medical appointment within 24-48 hours"
        else:
            self.recommended_action = "✓ Monitor symptoms at home. Seek care if symptoms develop or worsen"
        
        # Add age-related context
        if age < 5:
            self.explanations.append("ℹ️  Very young age - lower threshold for seeking care recommended")
        elif age > 65:
            self.explanations.append("ℹ️  Senior age - monitor closely and seek care sooner")
        
        return {
            'urgency': self.urgency_level,
            'explanations': self.explanations,
            'recommended_action': self.recommended_action,
            'risk_factors': self._get_risk_factors(symptoms_dict)
        }
    
    def _get_risk_factors(self, symptoms_dict):
        """Identify key risk factors present"""
        risk_factors = []
        
        if symptoms_dict.get('difficulty_breathing'):
            risk_factors.append('Respiratory distress')
        if symptoms_dict.get('chest_pain'):
            risk_factors.append('Cardiac symptoms')
        if symptoms_dict.get('fever') and symptoms_dict.get('age', 0) > 45:
            risk_factors.append('Age-related fever risk')
        if symptoms_dict.get('blood_pressure') == 'High':
            risk_factors.append('Hypertension')
        
        return risk_factors if risk_factors else ['No major risk factors identified']
    
    @staticmethod
    def validate_inputs(symptoms_dict):
        """
        Validate user inputs
        
        Returns:
            (is_valid, error_message)
        """
        required_fields = ['age', 'blood_pressure']
        
        for field in required_fields:
            if field not in symptoms_dict or symptoms_dict[field] is None:
                return False, f"Missing required field: {field}"
        
        try:
            age = int(symptoms_dict['age'])
            if age < 0 or age > 150:
                return False, "Age must be between 0 and 150"
        except (ValueError, TypeError):
            return False, "Age must be a valid number"
        
        valid_bp = ['Low', 'Normal', 'High']
        if symptoms_dict['blood_pressure'] not in valid_bp:
            return False, f"Blood pressure must be one of: {', '.join(valid_bp)}"
        
        return True, ""


def get_triage_explanation_text(result):
    """Format triage result for display"""
    explanation = f"""
╔═══════════════════════════════════════════════════════════╗
║                    TRIAGE ASSESSMENT RESULT               ║
╚═══════════════════════════════════════════════════════════╝

URGENCY LEVEL: {result['urgency']}

EXPLANATION:
"""
    for exp in result['explanations']:
        explanation += f"  {exp}\n"
    
    explanation += f"\nRECOMMENDED ACTION:\n{result['recommended_action']}\n"
    
    if result['risk_factors']:
        explanation += f"\nRISK FACTORS IDENTIFIED:\n"
        for rf in result['risk_factors']:
            explanation += f"  • {rf}\n"
    
    explanation += """
╔═══════════════════════════════════════════════════════════╗
║ DISCLAIMER: This tool provides preliminary symptom       ║
║ assessment only. It is NOT a medical diagnosis.          ║
║ Always consult with qualified healthcare professionals   ║
║ for proper medical evaluation and treatment.             ║
╚═══════════════════════════════════════════════════════════╝
"""
    
    return explanation
