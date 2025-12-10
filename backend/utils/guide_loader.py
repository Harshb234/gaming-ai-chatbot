import os

GUIDE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "guides")

def list_guides():
    """Returns list of available .md guide files"""
    return [f for f in os.listdir(GUIDE_DIR) if f.endswith(".md")]

def load_guide(filename):
    """Reads the content of a specific markdown guide file."""
    file_path = os.path.join(GUIDE_DIR, filename)

    if not os.path.exists(file_path):
        return None

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def search_guides(keyword):
    """Search through all guides and return matching content."""
    results = []
    for file in list_guides():
        content = load_guide(file)
        if keyword.lower() in content.lower():
            results.append({
                "file": file,
                "content": content
            })
    return results
