from lib.search_utils import load_movies, load_stopwords
import string
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def tokenize(text):
    text = clean_text(text)
    stopwords = set(load_stopwords())
    #print(f"Stopwords: {stopwords}")
    tokens = []

    for word in text.split():
        if word and word not in stopwords:
            #print(word)
            word = stemmer.stem(word)
            tokens.append(word)
    return tokens

def has_matching_tokens(query_tokens, text_tokens):
    for qtok in query_tokens:
        for ttok in text_tokens:
            if qtok in ttok:
                return True
    return False

def search_keywords(query, n_results) -> list[dict]:
    # This function will implement the keyword search logic
    # For now, it just prints the query
    data = load_movies()
    results = []

    query_tokens = tokenize(query)

    for movie in data:
        movie_tokens = tokenize(movie['title'])
        if has_matching_tokens(query_tokens, movie_tokens):
            results.append(movie)
        if len(results) >= n_results:
            break
    return results