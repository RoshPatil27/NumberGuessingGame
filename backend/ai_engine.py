def generate_hint(last_guess, target):
    diff = abs(target - last_guess)

    if diff > 30:
        return "You are very far"
    elif diff > 15:
        return "Getting closer"
    elif diff > 5:
        return "Very close!"
    else:
        return "Almost there!"
    

def adaptive_difficulty(history):
    if len(history) < 5:
        return 100
    
    avg_attempts = sum(h["attempts"] for h in history) / len(history)

    if avg_attempts < 5:
        return 200  # increase difficulty
    elif avg_attempts > 10:
        return 50   # decrease difficulty
    return 100