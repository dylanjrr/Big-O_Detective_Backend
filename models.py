import numpy as np

class ComplexityModel:
    @staticmethod
    def constant(n):
        return 1.0
    
    @staticmethod
    def logarithmic(n):
        return np.log2(n)
    
    @staticmethod
    def linear(n):
        return n
    
    @staticmethod
    def linearithmic(n):
        return n * np.log2(n)
    
    @staticmethod
    def quadratic(n):
        return n * n
    
    @staticmethod
    def cubic(n):
        return n * n * n

def compute_r2(x, y):
    """Compute R² score for linear regression"""
    n = len(x)
    if n == 0:
        return 0.0
    
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xy = np.sum(x * y)
    sum_x2 = np.sum(x * x)
    
    denominator = n * sum_x2 - sum_x * sum_x
    if denominator == 0:
        return 0.0
    
    slope = (n * sum_xy - sum_x * sum_y) / denominator
    intercept = (sum_y - slope * sum_x) / n
    
    mean_y = sum_y / n
    
    ss_total = np.sum((y - mean_y) ** 2)
    ss_residual = np.sum((y - (slope * x + intercept)) ** 2)
    
    if ss_total == 0:
        return 0.0
    
    return 1.0 - (ss_residual / ss_total)

def evaluate_all(sizes, times):
    """Evaluate all complexity models against the data"""
    results = []
    
    models = [
        ("O(1)", ComplexityModel.constant),
        ("O(log n)", ComplexityModel.logarithmic),
        ("O(n)", ComplexityModel.linear),
        ("O(n log n)", ComplexityModel.linearithmic),
        ("O(n²)", ComplexityModel.quadratic),
        ("O(n³)", ComplexityModel.cubic)
    ]
    
    for name, func in models:
        transformed = np.array([func(n) for n in sizes])
        score = compute_r2(transformed, times)
        results.append({"modelName": name, "score": float(score)})
    
    return results

def find_best_model(results):
    """Find the model with the highest R² score"""
    if not results:
        return {"modelName": "Unknown", "score": 0.0}
    
    best = max(results, key=lambda x: x["score"])
    return best
