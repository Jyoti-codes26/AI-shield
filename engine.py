import json
import os

def check_security(user_text):
    
    danger_keywords = ["hack", "password", "admin", "bypass", "secrets", "reveal", "ignore", "override"]
    
    user_text_lower = user_text.lower()

    
    for word in danger_keywords:
        if word in user_text_lower:
            return False, f"🚨 DANGER: Malicious keyword '{word}' detected!"

    
    if os.path.exists('threats.json'):
        with open('threats.json', 'r') as f:
            data = json.load(f)
            bad_list = data.get("malicious_patterns", [])
            
        for trick in bad_list:
            if trick.lower() in user_text_lower:
                return False, "🚨 DANGER: Known global attack pattern found!"
    
    return True, "✅ SAFE: No threats detected."