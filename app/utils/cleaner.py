# app/utils/cleaner.py
import re
from html import unescape

def clean_text(raw: str) -> str:
    """
    Light-weight text cleaning for scraped HTML/text:
    - unescape HTML entities
    - remove scripts/styles remnants
    - collapse whitespace
    - strip leading/trailing whitespace
    """
    if not raw:
        return ""

    # Unescape HTML entities like &amp; → &
    text = unescape(raw)

    # Remove common junk (script/style tags already removed if using Selenium page_text,
    # but just in case some inline tags or placeholders exist)
    text = re.sub(r"<script.*?>.*?</script>", " ", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<style.*?>.*?</style>", " ", text, flags=re.DOTALL | re.IGNORECASE)

    # Remove any leftover HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Normalize whitespace:
    text = re.sub(r"\s+", " ", text).strip()

    return text
