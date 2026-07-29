from bs4 import BeautifulSoup


def extract_metadata(html: str):

    soup = BeautifulSoup(html, "lxml")

    title = ""

    if soup.title:
        title = soup.title.get_text(strip=True)

    description = ""

    meta = soup.find("meta", attrs={"name": "description"})

    if meta:
        description = meta.get("content", "")

    return {
        "title": title,
        "description": description
    }