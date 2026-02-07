"""
Smart Triage AI - Demo Script
Test the triage engine directly without web interface
"""

from rules import TriageEngine

def demo_triage_tests():
    """Run demo test cases to showcase the triage engine"""
    
    engine = TriageEngine()
    
    test_cases = [
        {
            'name': 'HIGH URGENCY - Respiratory Distress',
            'data': {
                'age': 55,
                'fever': True,
                'cough': True,
                'fatigue': False,
                'difficulty_breathing': True,
                'chest_pain': False,
                'blood_pressure': 'High'
            }
        },
        {
            'name': 'MEDIUM URGENCY - Fever with Age',
            'data': {
                'age': 50,
                'fever': True,
                'cough': False,
                'fatigue': True,
                'difficulty_breathing': False,
                'chest_pain': False,
                'blood_pressure': 'Normal'
            }
        },
        {
            'name': 'MEDIUM URGENCY - Cough and Fatigue',
            'data': {
                'age': 30,
                'fever': False,
                'cough': True,
                'fatigue': True,
                'difficulty_breathing': False,
                'chest_pain': False,
                'blood_pressure': 'Normal'
            }
        },
        {
            'name': 'LOW URGENCY - Minimal Symptoms',
            'data': {
                'age': 25,
                'fever': False,
                'cough': False,
                'fatigue': False,
                'difficulty_breathing': False,
                'chest_pain': False,
                'blood_pressure': 'Normal'
            }
        },
        {
            'name': 'HIGH URGENCY - Chest Pain Alert',
            'data': {
                'age': 45,
                'fever': False,
                'cough': False,
                'fatigue': False,
                'difficulty_breathing': False,
                'chest_pain': True,
                'blood_pressure': 'Normal'
            }
        },
        {
            'name': 'HIGH URGENCY - High Blood Pressure',
            'data': {
                'age': 40,
                'fever': False,
                'cough': False,
                'fatigue': False,
                'difficulty_breathing': False,
                'chest_pain': False,
                'blood_pressure': 'High'
            }
        }
    ]
    
    print("\n")
    print("="*70)
    print("SMART TRIAGE AI - ENGINE DEMO & TEST CASES".center(70))
    print("="*70)
    print("\n")
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{'─'*70}")
        print(f"TEST CASE {i}: {test_case['name']}")
        print(f"{'─'*70}\n")
        
        # Validate input
        is_valid, error_msg = engine.validate_inputs(test_case['data'])
        if not is_valid:
            print(f"❌ Validation Error: {error_msg}")
            continue
        
        # Run assessment
        result = engine.assess_triage(test_case['data'])
        
        # Display results
        print(f"INPUT DATA:")
        print(f"  Age: {test_case['data']['age']} years")
        print(f"  Blood Pressure: {test_case['data']['blood_pressure']}")
        
        symptoms_present = []
        if test_case['data']['fever']:
            symptoms_present.append('Fever')
        if test_case['data']['cough']:
            symptoms_present.append('Cough')
        if test_case['data']['fatigue']:
            symptoms_present.append('Fatigue')
        if test_case['data']['difficulty_breathing']:
            symptoms_present.append('Difficulty Breathing')
        if test_case['data']['chest_pain']:
            symptoms_present.append('Chest Pain')
        
        if symptoms_present:
            print(f"  Symptoms: {', '.join(symptoms_present)}")
        else:
            print(f"  Symptoms: None reported")
        
        print(f"\n{'ASSESSMENT RESULT:':^70}")
        
        # Urgency level with emoji
        urgency_emoji = {
            'High': '🚨',
            'Medium': '⚠️',
            'Low': '✓'
        }
        
        print(f"\n  {urgency_emoji[result['urgency']]} URGENCY LEVEL: {result['urgency'].upper()}")
        
        # Explanations
        print(f"\n  CONTRIBUTING FACTORS:")
        for explanation in result['explanations']:
            print(f"    {explanation}")
        
        # Recommended action
        print(f"\n  RECOMMENDED ACTION:")
        for line in result['recommended_action'].split('\n'):
            if line.strip():
                print(f"    {line}")
        
        # Risk factors
        if result['risk_factors']:
            print(f"\n  IDENTIFIED RISK FACTORS:")
            for factor in result['risk_factors']:
                print(f"    • {factor}")
        
        print(f"\n{'─'*70}")
    
    # Summary statistics
    print(f"\n\n{'='*70}")
    print("TEST SUMMARY".center(70))
    print(f"{'='*70}\n")
    
    high_count = sum(1 for tc in test_cases 
                     if 'HIGH' in tc['name'].upper())
    medium_count = sum(1 for tc in test_cases 
                       if 'MEDIUM' in tc['name'].upper())
    low_count = sum(1 for tc in test_cases 
                    if 'LOW' in tc['name'].upper())
    
    print(f"Total Test Cases: {len(test_cases)}")
    print(f"  🚨 High Urgency Cases: {high_count}")
    print(f"  ⚠️  Medium Urgency Cases: {medium_count}")
    print(f"  ✓ Low Urgency Cases: {low_count}")
    
    print(f"\n{'='*70}")
    print("DEMO COMPLETE".center(70))
    print(f"{'='*70}\n")
    
    print("Next Steps:")
    print("1. Run 'python app.py' to start the web application")
    print("2. Open http://localhost:5000 in your browser")
    print("3. Register/login and test the full interface")
    print("\n")


def interactive_demo():
    """Interactive mode to test custom inputs"""
    
    print("\n")
    print("="*70)
    print("SMART TRIAGE AI - INTERACTIVE DEMO".center(70))
    print("="*70)
    print("\n")
    
    engine = TriageEngine()
    
    while True:
        try:
            print("\nEnter symptom information (type 'quit' to exit):\n")
            
            # Get age
            age_input = input("Enter age (0-150): ").strip()
            if age_input.lower() == 'quit':
                print("Exiting demo. Thank you for testing Smart Triage AI!\n")
                break
            
            try:
                age = int(age_input)
            except ValueError:
                print("❌ Invalid age. Please enter a number.\n")
                continue
            
            # Get symptoms
            print("\nSelect symptoms (yes/no):")
            fever = input("  Fever? (y/n): ").strip().lower() in ['y', 'yes']
            cough = input("  Cough? (y/n): ").strip().lower() in ['y', 'yes']
            fatigue = input("  Fatigue? (y/n): ").strip().lower() in ['y', 'yes']
            breathing = input("  Difficulty Breathing? (y/n): ").strip().lower() in ['y', 'yes']
            chest = input("  Chest Pain? (y/n): ").strip().lower() in ['y', 'yes']
            
            # Get blood pressure
            print("\nBlood Pressure Status:")
            print("  1) Low")
            print("  2) Normal (default)")
            print("  3) High")
            bp_choice = input("  Select (1-3): ").strip()
            
            bp_map = {'1': 'Low', '2': 'Normal', '3': 'High'}
            bp = bp_map.get(bp_choice, 'Normal')
            
            # Prepare data
            symptoms = {
                'age': age,
                'fever': fever,
                'cough': cough,
                'fatigue': fatigue,
                'difficulty_breathing': breathing,
                'chest_pain': chest,
                'blood_pressure': bp
            }
            
            # Validate
            is_valid, error_msg = engine.validate_inputs(symptoms)
            if not is_valid:
                print(f"\n❌ Validation Error: {error_msg}\n")
                continue
            
            # Assess
            result = engine.assess_triage(symptoms)
            
            # Display result
            print("\n" + "="*70)
            print("TRIAGE ASSESSMENT RESULT".center(70))
            print("="*70 + "\n")
            
            urgency_emoji = {'High': '🚨', 'Medium': '⚠️', 'Low': '✓'}
            print(f"{urgency_emoji[result['urgency']]} URGENCY LEVEL: {result['urgency'].upper()}\n")
            
            print("FACTORS:")
            for exp in result['explanations']:
                print(f"  {exp}")
            
            print(f"\nRECOMMENDED ACTION:")
            for line in result['recommended_action'].split('\n'):
                if line.strip():
                    print(f"  {line}")
            
            if result['risk_factors']:
                print(f"\nRISK FACTORS:")
                for rf in result['risk_factors']:
                    print(f"  • {rf}")
            
            print("\n" + "="*70 + "\n")
            
            again = input("Test another case? (y/n): ").strip().lower()
            if again not in ['y', 'yes']:
                print("\nThank you for testing Smart Triage AI!\n")
                break
        
        except KeyboardInterrupt:
            print("\n\nDemo interrupted. Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")
            continue


if __name__ == '__main__':
    import sys
    
    print("\nSmart Triage AI - Demo Script")
    print("="*70)
    print("\nOptions:")
    print("  1) Run automated test cases (default)")
    print("  2) Interactive mode")
    print("")
    
    choice = input("Select option (1 or 2, press Enter for 1): ").strip() or '1'
    
    if choice == '2':
        interactive_demo()
    else:
        demo_triage_tests()
