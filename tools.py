# tools.py

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "ERROR"

def search_tool(query):
    fake_db = {
        "capital of india": "New Delhi",
        "python creator": "Guido van Rossum"
    }
    return fake_db.get(query.lower(), "Not Found")
