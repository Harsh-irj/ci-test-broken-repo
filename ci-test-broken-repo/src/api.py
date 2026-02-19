from src.calculator import divide

def calculate_ratio(a, b):
    result = divide(a, b)   
    return {
        "input_a": a,
        "input_b": b,
        "result": result
    }
