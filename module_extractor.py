import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import sys
import json
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "sample_output.json")


def fetch_page(url):
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=10
    )
    response.raise_for_status()
    return response.text


def extract_headings_with_levels(html):
    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    headings = []
    for tag in soup.find_all(["h2", "h3"]):
        text = tag.get_text(strip=True)
        if text:
            headings.append((tag.name, text))

    return headings


def build_modules(headings):
    modules = []
    current_module = None

    for level, text in headings:
        if level == "h2":
            current_module = {
                "module": text,
                "Description": f"Information related to {text}.",
                "Submodules": {}
            }
            modules.append(current_module)

        elif level == "h3" and current_module:
            current_module["Submodules"][text] = f"Details about {text}."

    return modules


def save_to_json(data):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print("✅ JSON file saved at:")
    print(OUTPUT_FILE)


def main():
    if len(sys.argv) < 2:
        print("Usage: python module_extractor.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    html = fetch_page(url)

    headings = extract_headings_with_levels(html)
    modules = build_modules(headings)

    print("Total modules:", len(modules))
    save_to_json(modules)


if __name__ == "__main__":
    main()
