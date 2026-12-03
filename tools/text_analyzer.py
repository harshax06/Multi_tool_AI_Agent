
def analyze_text(text: str):

    if not text.strip():
        raise ValueError("Text cannot be empty")

    words = text.split()

    word_count = len(words)

    character_count = len(text)

    sentence_count = sum(
        text.count(mark)
        for mark in [".", "!", "?"]
    )

    return {
        "word_count": word_count,
        "character_count": character_count,
        "sentence_count": sentence_count
    }
