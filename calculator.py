def evaluate_code(code):
    try:
        result = eval(code)
        return result
    except Exception as e:
        return f"Error: {str(e)}"