from collections import deque

campus_map = {
    "helpdesk": ["corridor", "library"],
    "corridor": ["helpdesk", "admin", "lab"],
    "library": ["helpdesk", "cafeteria"],
    "admin": ["corridor", "registration"],
    "lab": ["corridor", "cafeteria"],
    "registration": ["admin"],
    "cafeteria": ["library", "lab"]
}

services = {
    "library": {
        "keywords": ["library", "book", "books", "borrow", "study"],
        "reply": "You can borrow books and study in the library."
    },
    "registration": {
        "keywords": ["registration", "register", "admission", "enroll", "form"],
        "reply": "Visit the registration office for enrollment and forms."
    },
    "lab": {
        "keywords": ["lab", "computer", "pc", "coding", "internet"],
        "reply": "The computer lab is open for practical work and coding."
    },
    "cafeteria": {
        "keywords": ["cafeteria", "cafe", "food", "eat", "lunch", "chai"],
        "reply": "Head to the cafeteria for food and drinks."
    }
}

def clean_text(text):
    text = text.lower()
    for ch in "?!.,;:'\"":
        text = text.replace(ch, "")
    return text.split()

def find_service(tokens):
    for name, info in services.items():
        for word in tokens:
            if word in info["keywords"]:
                return name
    return None

def bfs_route(start, goal):
    queue = deque([[start]])
    visited = set([start])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        for next_node in campus_map[node]:
            if next_node not in visited:
                visited.add(next_node)
                queue.append(path + [next_node])

    return None

def run_guide(query):
    tokens = clean_text(query)
    service = find_service(tokens)

    if service is None:
        print("Query:", query)
        print("Sorry, I did not understand that. Try asking about library, registration, lab, or cafeteria.\n")
        return

    route = bfs_route("helpdesk", service)
    print("Query:", query)
    print("Service:", service)
    print("Route:", " -> ".join(route))
    print("Response:", services[service]["reply"], "\n")

run_guide("I need help with the library")
run_guide("Where is the registration office?")
run_guide("Where can I eat lunch?")
run_guide("Where is the parking lot?")