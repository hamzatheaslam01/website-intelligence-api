from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str = ""):

    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)

    return {
        "success": True,
        "page": {
            "title": soup.title.string if soup.title else "",
            "text": text
        }
    }