from bs4 import BeautifulSoup
from urllib.parse import urljoin


LINK_PATTERNS = {
    "about": [
        "about",
        "our story",
        "who we are"
    ],

    "services": [
        "service",
        "treatment",
        "solutions",
        "what we do"
    ],

    "contact": [
        "contact",
        "reach us",
        "get in touch"
    ],

    "booking": [
        "book",
        "appointment",
        "schedule"
    ],

    "pricing": [
        "pricing",
        "prices",
        "cost",
        "fees"
    ],

    "team": [
        "team",
        "staff",
        "doctors",
        "dentists",
        "our people"
    ]
}


def extract_links(html: str, base_url: str):

    soup = BeautifulSoup(html, "lxml")

    important_links = []

    seen = set()

    for link in soup.find_all("a", href=True):

        href = link["href"]

        text = link.get_text(" ", strip=True)

        combined = f"{text} {href}".lower()

        for link_type, keywords in LINK_PATTERNS.items():

            if any(keyword in combined for keyword in keywords):

                full_url = urljoin(base_url, href)

                if full_url not in seen:

                    seen.add(full_url)

                    important_links.append({
                        "type": link_type,
                        "text": text,
                        "url": full_url
                    })

                break

    return important_links