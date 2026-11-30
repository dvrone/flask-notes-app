import re

import markdown
import nh3

ALLOWED_TAGS = {
    "a",
    "abbr",
    "blockquote",
    "br",
    "code",
    "del",
    "div",
    "em",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "hr",
    "img",
    "li",
    "ol",
    "p",
    "pre",
    "span",
    "strong",
    "sub",
    "sup",
    "table",
    "tbody",
    "td",
    "th",
    "thead",
    "tr",
    "ul",
}

ALLOWED_ATTRIBUTES = {
    "a": {"href", "title"},
    "img": {"src", "alt", "title", "width", "height"},
    "code": {"class"},
    "div": {"class"},
    "span": {"class"},
    "th": {"align"},
    "td": {"align"},
}

LATEX_DELIMITERS = re.compile(r"\\[()[\]]")


def render_markdown(content: str) -> str:
    """Convert Markdown content into sanitized HTML."""

    placeholders = {}

    def protect_delimiter(match):
        token = f"LATEXDELIMITER{len(placeholders)}END"
        placeholders[token] = match.group()
        return token

    protected_content = LATEX_DELIMITERS.sub(
        protect_delimiter,
        content,
    )

    html = markdown.markdown(
        protected_content,
        extensions=[
            "extra",
            "codehilite",
            "sane_lists",
        ],
    )

    html = nh3.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes={"http", "https", "mailto"},
        strip_comments=True,
    )

    for token, delimiter in placeholders.items():
        html = html.replace(token, delimiter)

    return html
