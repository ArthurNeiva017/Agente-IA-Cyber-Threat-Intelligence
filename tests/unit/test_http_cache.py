from app.integrations.http.cache import HTTPCache


def test_cache_set_and_get():

    cache = HTTPCache()

    cache.set("key", {"value": 1})

    assert cache.get("key") == {"value": 1}


def test_cache_miss():

    cache = HTTPCache()

    assert cache.get("unknown") is None


def test_cache_clear():

    cache = HTTPCache()

    cache.set("key", "value")

    cache.clear()

    assert cache.get("key") is None


def test_cache_expiration(monkeypatch):

    clock = [100.0]

    monkeypatch.setattr(
        "app.integrations.http.cache.time.monotonic",
        lambda: clock[0],
    )

    cache = HTTPCache(ttl_seconds=1)

    cache.set("key", "value")

    clock[0] = 102.0

    assert cache.get("key") is None


def test_cache_max_entries():

    cache = HTTPCache(max_entries=2)

    cache.set("a", 1)

    cache.set("b", 2)

    cache.set("c", 3)

    assert cache.get("a") is None

    assert cache.get("c") == 3


def test_cache_key_consistency():

    first = HTTPCache.build_key(
        "source",
        "https://api.example.com/",
        {"a": 1, "b": 2},
    )

    second = HTTPCache.build_key(
        "source",
        "https://api.example.com/",
        {"b": 2, "a": 1},
    )

    assert first == second


def test_cache_size_limit():

    cache = HTTPCache(max_bytes=10)

    cache.set(
        "large",
        "A" * 100,
    )

    assert cache.get("large") is None
