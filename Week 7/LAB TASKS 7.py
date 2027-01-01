from collections import deque

graph = {
    "Helpdesk": ["Admissions", "Student Affairs"],
    "Admissions": ["Helpdesk", "Registrar", "Accounts Office"],
    "Student Affairs": ["Helpdesk", "IT Support", "Library"],
    "Registrar": ["Admissions", "Accounts Office", "Library"],
    "Accounts Office": ["Admissions", "Registrar", "IT Support"],
    "IT Support": ["Student Affairs", "Accounts Office", "Library"],
    "Library": ["Student Affairs", "Registrar", "IT Support"],
}

keywords = {
    "Registrar": ["registration", "register", "transcript", "course", "timetable"],
    "Accounts Office": ["fee", "fees", "challan", "payment", "pay", "dues"],
    "IT Support": ["wifi", "internet", "password", "portal", "login", "email"],
    "Library": ["book", "books", "library", "borrow", "study", "card"],
    "Admissions": ["admission", "admissions", "apply", "merit", "entry"],
    "Student Affairs": ["club", "event", "sports", "hostel", "complaint"],
}

messages = {
    "Registrar": "Go to Registrar for registration, courses, or transcripts.",
    "Accounts Office": "Go to Accounts Office for fee challans and payments.",
    "IT Support": "Go to IT Support for wifi, portal login, or email issues.",
    "Library": "Go to Library for books and study rooms.",
    "Admissions": "Go to Admissions for applications and merit lists.",
    "Student Affairs": "Go to Student Affairs for clubs, events, or hostel help.",
}

def clean(text):
    text = text.lower()
    for ch in "?!.,":
        text = text.replace(ch, "")
    return text.split()

def find_service(words):
    for service, keys in keywords.items():
        for w in words:
            if w in keys:
                return service
    return "Unknown"

def bfs(start, goal):
    queue = deque([[start]])
    visited = [start]
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for nxt in graph[node]:
            if nxt not in visited:
                visited.append(nxt)
                queue.append(path + [nxt])
    return None

while True:
    query = input("Ask (or exit): ")
    if query.lower() == "exit":
        break
    words = clean(query)
    service = find_service(words)
    if service == "Unknown":
        print("Service: Not found. Try asking about fees, registration, wifi, or library.")
    else:
        path = bfs("Helpdesk", service)
        print("Service:", service)
        print("Path:", " -> ".join(path))
        print("Info:", messages[service])
    print("Note: Simple lab assistant, not official university advice.\n")
