from app.reading_engine.engine import Fragment, group_lines, join_lines, sentence_segments, reconstruct_page

def test_fragments_group_left_to_right_on_same_line():
    lines = group_lines([Fragment("world", 50, 100, 30, 10), Fragment("Hello", 10, 100, 30, 10)])
    assert len(lines) == 1
    assert lines[0].text == "Hello world"

def test_hyphenated_line_break_is_repaired():
    from app.reading_engine.engine import TextLine
    assert join_lines([TextLine("docu-", 0, 10, 20, 0), TextLine("ment", 0, 0, 20, -10)]) == "document"

def test_sentence_boundaries_keep_punctuation():
    assert sentence_segments("First sentence. Second sentence!") == ["First sentence.", "Second sentence!"]

def test_reconstruct_page_returns_structured_text():
    result = reconstruct_page([Fragment("A sentence.", 10, 100, 60, 10)], 600)
    assert result["text"] == "A sentence."
    assert result["sentences"] == ["A sentence."]
