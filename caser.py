def capitalize_words(text):
    """Capitalize the first character of each word in the text."""
    return " ".join(word.capitalize() for word in text.split())
