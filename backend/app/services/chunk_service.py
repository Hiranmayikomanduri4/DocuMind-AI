def create_chunks(pages, chunk_size=500, overlap=100):
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    chunks = []

    for page in pages:
        text = page["text"].strip()
        page_number = page["page_number"]

        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))

            if end < len(text):
                boundary = text.rfind(" ", start, end)
                if boundary > start:
                    end = boundary

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "page_number": page_number,
                    "text": chunk_text
                })

            if end >= len(text):
                break

            next_start = max(end - overlap, start + 1)

            # Move the next starting position to a word boundary
            while next_start < len(text) and text[next_start] != " ":
                next_start += 1

            start = next_start + 1

    return chunks
