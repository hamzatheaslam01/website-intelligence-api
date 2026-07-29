from extractors.text import extract_text
from extractors.metadata import extract_metadata
from extractors.contact import extract_contacts


def parse_html(html: str, base_url: str = ""):

    metadata = extract_metadata(html)

    text = extract_text(html)

    contacts = extract_contacts(html)

    return {
        "success": True,
        "page": {
            **metadata,
            **contacts,
            "text": text
        }
    }