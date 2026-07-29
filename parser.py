from extractors.text import extract_text
from extractors.metadata import extract_metadata
from extractors.contact import extract_contacts
from extractors.links import extract_links

def parse_html(html: str, base_url: str = ""):

    metadata = extract_metadata(html)

    text = extract_text(html)

    contacts = extract_contacts(html)

    links = extract_links(html, base_url)

    return {
    "success": True,
    "page": {
        **metadata,
        **contacts,
        "important_links": links,
        "text": text
    }
}