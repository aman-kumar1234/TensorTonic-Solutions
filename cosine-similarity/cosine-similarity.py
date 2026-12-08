import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a = np.array(a)
    b = np.array(b)
    dot = np.dot(a,b)
    mag_a = np.linalg.norm(a)
    mag_b = np.linalg.norm(b)
    if  mag_a!=0 and mag_b!=0:
        similarity = dot / (mag_a * mag_b)
        return similarity
    else:
        return 0
    
    pass