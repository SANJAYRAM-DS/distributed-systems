#Client -> KV server

store = {}

def put(key, value):
    store[key] = value
    return "OK"

def get(key):
    return store.get(key, "NOT_FOUND")

def delete(key):
    if key in store:
        del store[key]
        return "DELETED"
    return "NOT_FOUNT"

"""
Test:

put("name", "Sanjay")
print(get("name"))
delete("name")
print(get("name"))
"""