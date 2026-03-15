from lib.search_utils import load_movies


def search_keywords(query, n_results) -> list[dict]:
    # This function will implement the keyword search logic
    # For now, it just prints the query
    data = load_movies()
    results = []
    for movie in data:
        if query in movie['title']:
            results.append(movie)
        if len(results) >= n_results:
            break
    return results