import webbrowser 
import urllib.parse 

def search_google(command):
    query = command
    for phrase in ["search for", "search", "find", "look up"]:
        query = query.replace(phrase, "").strip()
    webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(query)}") 
    return f"Searching for {query}"