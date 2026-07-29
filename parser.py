from extractors.text import extract_text
from extractors.metadata import extract_metadata


def parse_html(html: str, base_url: str = ""):

    metadata = extract_metadata(html)

    text = extract_text(html)

    return {
        "success": True,
        "page": {
            **metadata,
            "text": text
        }
    }