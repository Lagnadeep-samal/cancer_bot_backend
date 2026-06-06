import hashlib

CACHE = {}

def generate_cache_key(query):

    return hashlib.md5(
        query.encode()
    ).hexdigest()

def get_cached_response(query):

    key = generate_cache_key(query)

    return CACHE.get(key)

def save_cache(query, response):

    key = generate_cache_key(query)

    CACHE[key] = response