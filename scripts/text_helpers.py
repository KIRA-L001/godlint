"""Small text helpers shared across godlint tooling scripts.

These are dependency-free, pure functions so they can be imported by any
script or used standalone.
"""


def truncate(text, limit=80, suffix="..."):
    """Truncate `text` to `limit` characters, appending `suffix` if cut."""
    if len(text) <= limit:
        return text
    return text[: limit - len(suffix)] + suffix


def slugify(text):
    """Return a lowercase, dash-separated slug suitable for filenames/ids."""
    import re
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def dedupe_ordered(items):
    """Return items with duplicates removed while preserving first-seen order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    assert truncate("hello world", 5) == "he..."
    assert slugify("Hello, World!") == "hello-world"
    assert dedupe_ordered([1, 2, 1, 3, 2]) == [1, 2, 3]
    print("text_helpers self-test passed")
