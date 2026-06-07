import re
from zxcvbn import zxcvbn

def analyze_password(password):
    if not password:
        return {
            'score': 0,
            'category': 'Weak',
            'feedback': ['Please enter a password.'],
            'criteria': {
                'length': False,
                'uppercase': False,
                'lowercase': False,
                'numbers': False,
                'special': False
            }
        }

    # 1. Criteria Checks
    length_ok = len(password) >= 8
    has_upper = bool(re.search(r'[A-Z]', password))
    has_lower = bool(re.search(r'[a-z]', password))
    has_number = bool(re.search(r'[0-9]', password))
    has_special = bool(re.search(r'[^A-Za-z0-9]', password))

    criteria = {
        'length': length_ok,
        'uppercase': has_upper,
        'lowercase': has_lower,
        'numbers': has_number,
        'special': has_special
    }

    # 2. Zxcvbn for advanced dictionary and pattern matching
    results = zxcvbn(password)
    zxcvbn_score = results['score'] # 0 to 4
    
    # 3. Calculate an overall score 0-100
    # Base score on zxcvbn (0-4 maps to roughly 0, 25, 50, 75, 100)
    score = zxcvbn_score * 20
    
    # Add minor bonuses for fulfilling our specific criteria if zxcvbn missed them or to bump up
    criteria_met = sum(criteria.values())
    score += criteria_met * 4 # Max +20
    
    # Ensure score stays in 0-100 range
    score = min(max(score, 0), 100)

    # 4. Categorize
    if score < 40:
        category = 'Weak'
    elif score < 70:
        category = 'Medium'
    elif score < 90:
        category = 'Strong'
    else:
        category = 'Very Strong'

    # 5. Feedback / Suggestions
    feedback = []
    if results['feedback']['warning']:
        feedback.append(results['feedback']['warning'])
    
    for sug in results['feedback']['suggestions']:
        feedback.append(sug)

    # Add custom feedback if criteria are missing
    if not length_ok:
        feedback.append("Increase password length to at least 8 characters.")
    if not has_upper:
        feedback.append("Add uppercase letters.")
    if not has_lower:
        feedback.append("Add lowercase letters.")
    if not has_number:
        feedback.append("Include numbers.")
    if not has_special:
        feedback.append("Add special characters (e.g., @, #, $, !).")
        
    # Deduplicate feedback while preserving order
    feedback = list(dict.fromkeys(feedback))

    return {
        'score': score,
        'category': category,
        'feedback': feedback,
        'criteria': criteria
    }
