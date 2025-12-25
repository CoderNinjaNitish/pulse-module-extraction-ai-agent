# Pulse – Module Extraction AI Agent

## Overview
This project is an AI-powered tool that extracts structured information from
documentation-based help websites. It identifies key product modules,
their submodules, and generates clear descriptions based only on the
content present in the documentation.

The goal of this project is to help product and engineering teams quickly
understand how a product is structured from its official help resources.

---

## Features
- Accepts one or more documentation URLs as input
- Crawls and processes server-rendered documentation pages
- Identifies:
  - Modules (main sections)
  - Submodules (sub-sections under each module)
- Generates structured JSON output
- Clean, modular, and easy-to-extend Python code

---

## Technology Stack
- Python 3.x
- Requests
- BeautifulSoup
- lxml

---

## Project Structure
pulse_module_extractor/
- module_extractor.py
- requirements.txt
- README.md
- output/sample_output.json
- demo/

---

## How It Works
1. Fetches documentation HTML
2. Removes navigation and non-content elements
3. Uses headings:
   - h2 as Modules
   - h3 as Submodules
4. Groups content logically
5. Outputs structured JSON

---

## Usage
Activate virtual environment:
venv\Scripts\activate

Run script:
python module_extractor.py https://wordpress.org/documentation/

---

## Sample Output
Output is saved in:
output/sample_output.json

---

## Assumptions
- Documentation is server-rendered
- Headings represent structure

---

## Limitations
- JS-rendered sites not supported
- Single URL at a time

---

## Demo
Demo explanation will be provided in demo folder.

---

## Author
Assignment submission for Pulsegen Technologies
