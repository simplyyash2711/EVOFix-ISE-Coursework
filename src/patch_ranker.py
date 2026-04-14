def rank_patches(patches):
    if not patches:
        return None

    scored = []

    for p in patches:
        score = 0
        if p["success"]:
            score += 50
        
        # Penalize if there's error output
        if p["error"].strip() == "":
            score += 20
        else:
            score -= len(p["error"]) * 0.1

        scored.append((score, p))

    # Sort patches in descending order based on score
    scored.sort(reverse=True, key=lambda x: x[0])
    
    # Return the best patch
    return scored[0][1]
