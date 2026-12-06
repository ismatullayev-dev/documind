def search(text, query):
    if not query.strip():
        raise ValueError("Search query is empty")
    return [{"line":n,"text":line} for n,line in enumerate(text.splitlines(),1)
            if query.casefold() in line.casefold()]
