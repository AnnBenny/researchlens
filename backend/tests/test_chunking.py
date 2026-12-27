from app.processing.chunking import chunk_text


def test_chunks_overlap():
    text = " ".join(str(n) for n in range(500))
    chunks = chunk_text(text)
    assert len(chunks) == 3
    assert chunks[1].split()[0] == "160"