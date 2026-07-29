from bs4 import BeautifulSoup
from readability import Document


def extract_text(html: str) -> str:
    """
    Extract the main readable content from an HTML page.
    """

    readable_html = Document(html).summary()

    soup = BeautifulSoup(readable_html, "lxml")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    return soup.get_text(separator=" ", strip=True)