import re
from bs4 import BeautifulSoup


EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(\+?\d[\d\s().-]{7,}\d)"
)


def extract_contacts(html: str):

    soup = BeautifulSoup(html, "lxml")

    text = soup.get_text(" ", strip=True)

    emails = sorted(set(EMAIL_PATTERN.findall(text)))

    phones = sorted(set(
        phone.strip()
        for phone in PHONE_PATTERN.findall(text)
    ))

    return {
        "emails": emails,
        "phones": phones
    }