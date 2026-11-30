from apps.notes.services.markdown import render_markdown


def test_markdown_headings_and_formatting():
    html = render_markdown("# Heading\n\n**Bold** and *italic*")

    assert "<h1>Heading</h1>" in html
    assert "<strong>Bold</strong>" in html
    assert "<em>italic</em>" in html


def test_markdown_lists_and_tables():
    content = """
- Python
- Kotlin

| Language | Type |
| --- | --- |
| Python | Dynamic |
"""

    html = render_markdown(content)

    assert "<ul>" in html
    assert "<li>Python</li>" in html
    assert "<table>" in html


def test_latex_expressions_are_preserved():
    content = r"Inline: \(E = mc^2\)"

    html = render_markdown(content)

    assert r"\(E = mc^2\)" in html


def test_code_blocks_have_syntax_highlighting():
    content = """
```python
def hello():
    print("Hello")
```
"""

    html = render_markdown(content)

    assert "codehilite" in html
    assert "class=" in html
    assert "Hello" in html


def test_xss_script_is_removed():
    content = '<script>alert("XSS")</script>'

    html = render_markdown(content)

    assert "<script>" not in html
    assert "</script>" not in html


def test_xss_event_handlers_are_removed():
    content = '<img src="x" onerror="alert(1)">'

    html = render_markdown(content)

    assert "onerror" not in html


def test_javascript_links_are_removed():
    content = "[Click](javascript:alert(1))"

    html = render_markdown(content)

    assert "javascript:" not in html
