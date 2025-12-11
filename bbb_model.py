
import math

def size_transfer_function(size_nm: float) -> float:
    size_nm = max(size_nm, 0.1)
    x = math.log10(size_nm)
    mu = math.log10(50)
    sigma = 0.25
    return math.exp(-0.5 * ((x - mu) / sigma) ** 2)

def compute_probability_only_size(size_nm: float) -> float:
    score = size_transfer_function(size_nm)
    Z = 3 * score - 2
    return 1 / (1 + math.exp(-Z))

# === CORONA MODELS ===

def corona_tiny(size_nm: float) -> float:
    if size_nm < 10:
        return 0.1
    else:
        return 0.0

def corona_mid(size_nm: float) -> float:
    if 50 <= size_nm <= 150:
        return 1.0
    return 0.0

def corona_large(size_nm: float) -> float:
    if size_nm > 200:
        return max(0.0, 1 - (size_nm - 200)/200)
    return 0.0

# === ENDOCYTOSIS MODEL ===

def endocytosis_efficiency_function(size_nm: float) -> float:
    if size_nm < 20:
        return 0.15
    if 50 <= size_nm <= 150:
        return 1.0
    if 200 <= size_nm <= 300:
        return max(0.2, 1 - (size_nm - 150)/150)
    if size_nm > 300:
        return 0.0
    return 0.4
