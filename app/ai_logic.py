import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def calculate_health_score(latency_history):
    """
    Uses Linear Regression to see if latency is 'trending' upward (getting worse).
    Returns a score from 0 (Critical) to 100 (Perfect).
    """
    if not latency_history or len(latency_history) < 3:
        return 100 # Not enough data yet
    
    # Convert '12ms' strings to floats
    data = []
    for x in latency_history:
        if isinstance(x, str) and 'ms' in x:
            data.append(float(x.replace('ms', '')))
        elif isinstance(x, (int, float)):
            data.append(float(x))
        else:
            data.append(1000.0)
    
    # X = time steps [0, 1, 2...], Y = latency values
    X = np.array(range(len(data))).reshape(-1, 1)
    y = np.array(data)
    
    model = LinearRegression().fit(X, y)
    trend = model.coef_[0] # This represents the 'slope' of latency
    
    # Scoring Logic: If slope is positive, latency is increasing (bad)
    score = 100 - (trend * 5)
    return float(max(0, min(100, round(score, 2))))

def analyze_devices(devices):
    """
    Appends an 'ai_risk_assessment' to each device.
    """
    for d in devices:
        # For Phase 4, we simulate history. 
        # In a real app, you'd pull this from a database.
        history = [d.get('latency', '10ms')] * 5 
        score = calculate_health_score(history)
        
        if score < 50:
            risk_level = "CRITICAL"
        elif score < 80:
            risk_level = "WARNING"
        else:
            risk_level = "STABLE"
        
        d['risk_level'] = risk_level
        d['health_score'] = score
    return devices
