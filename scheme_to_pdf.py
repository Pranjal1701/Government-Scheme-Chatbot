import os
import time
import json
import hashlib
import requests
from bs4 import BeautifulSoup
from fpdf import FPDF
from apscheduler.schedulers.background import BackgroundScheduler
from urllib.parse import urljoin
from playwright.sync_api import sync_playwright

# ─── CONFIG ───────────────────────────────────────────────
SAVE_FOLDER = r"C:\Users\arora\Downloads\FINAL_MAJOR_13_03\FINAL_MAJORmidd\FINAL_MAJOR\CHATBOTbolt\project\data\pdfs"
PROCESSED_FILE = os.path.join(SAVE_FOLDER, "_processed.json")
RUN_HOUR = 7
DELAY = 2.0

# All category URLs from india.gov.in
CATEGORY_URLS = [
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=12&schemeCategoryName=Agriculture%2C%20Rural%20%26%20Environment",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=8&schemeCategoryName=Benefits%20%26%20Social%20development",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=16&schemeCategoryName=Business%20%26%20Self-employed",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=11&schemeCategoryName=Citizenship%2C%20Visa%20%26%20Passports",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=17&schemeCategoryName=Defence%20%26%20Foreign%20affairs",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=9&schemeCategoryName=Driving%20%26%20Transport",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=1&schemeCategoryName=Education%20%26%20Learning",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=18&schemeCategoryName=Governance%20%26%20Planning",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=5&schemeCategoryName=Health%20%26%20Wellness",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=3&schemeCategoryName=Housing%20%26%20Local%20services",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=15&schemeCategoryName=Infrastructure%20%26%20Industries",
    "https://www.india.gov.in/my-government/schemes/search?schemeCategory=2&schemeCategoryName=Jobs",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}
# ──────────────────────────────────────────────────────────

os.makedirs(SAVE_FOLDER, exist_ok=True)


# ─────────────────────────────────────────────────────────
# STEP 1: Get all scheme links from myscheme.gov.in
# ─────────────────────────────────────────────────────────

def get_scheme_links() -> list[dict]:
    """Scrape all scheme detail page links."""
    all_schemes = []
    seen = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for cat_url in CATEGORY_URLS:
            page_num = 1
            while True:
                url = f"{cat_url}&pagenumber={page_num}"
                print(f"[Scraper] {url[:80]}...")
                try:
                    page.goto(url, wait_until="networkidle", timeout=30000)
                    time.sleep(2)
                    html = page.content()
                    soup = BeautifulSoup(html, "html.parser")

                    found = []
                    for a in soup.find_all("a", href=True):
                        href = a["href"]
                        # myscheme detail links look like /schemes/scheme-slug
                        if (
                            "myscheme.gov.in/schemes/" in href or
                            "/schemes/" in href
                        ) and href not in seen:
                            full = href if href.startswith("http") else f"https://www.myscheme.gov.in{href}"
                            title = a.get_text(strip=True)
                            if title and len(title) > 5:
                                seen.add(href)
                                found.append({"title": title, "url": full})

                    if not found:
                        print(f"  No schemes on page {page_num}, moving to next category.")
                        break

                    all_schemes.extend(found)
                    print(f"  Page {page_num}: {len(found)} schemes")
                    page_num += 1
                    time.sleep(DELAY)

                except Exception as e:
                    print(f"  Error: {e}")
                    break

        browser.close()

    print(f"[Scraper] Total: {len(all_schemes)} schemes found.")
    return all_schemes


# ─────────────────────────────────────────────────────────
# STEP 2: Scrape scheme detail page → extract sections
# ─────────────────────────────────────────────────────────

SECTION_NAMES = [
    "Details",
    "Objectives",
    "Important Features",
    "Benefits",
    "Eligibility",
    "Application Process",
    "Documents Required",
    "Frequently Asked Questions",
    "Sources And References",
]

def scrape_scheme(url: str) -> dict:
    """Scrape a myscheme.gov.in detail page and return structured sections."""
    result = {"url": url, "sections": {}}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            pg = browser.new_page()
            pg.goto(url, wait_until="networkidle", timeout=30000)
            time.sleep(2)
            html = pg.content()
            browser.close()

        soup = BeautifulSoup(html, "html.parser")

        # Get scheme title
        title_tag = soup.find("h1") or soup.find("h2")
        result["title"] = title_tag.get_text(strip=True) if title_tag else "Unknown Scheme"

        # Remove nav/footer/scripts
        for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
            tag.decompose()

        full_text = soup.get_text(separator="\n")
        lines = [l.strip() for l in full_text.splitlines() if l.strip()]

        # Parse into sections
        current_section = "Details"
        current_lines = []

        for line in lines:
            # Check if line matches a known section heading
            matched = None
            for sec in SECTION_NAMES:
                if line.lower().startswith(sec.lower()) or line.lower() == sec.lower():
                    matched = sec
                    break

            if matched:
                if current_lines:
                    result["sections"][current_section] = "\n".join(current_lines)
                current_section = matched
                current_lines = []
            else:
                if len(line) > 3:
                    current_lines.append(line)

        if current_lines:
            result["sections"][current_section] = "\n".join(current_lines)

    except Exception as e:
        print(f"  [Scrape Error] {e}")

    return result


# ─────────────────────────────────────────────────────────
# STEP 3: Create PDF matching your exact format
# ─────────────────────────────────────────────────────────

def safe(text: str) -> str:
    return str(text).encode("latin-1", errors="replace").decode("latin-1")


def create_pdf(title: str, url: str, sections: dict, filepath: str):
    """Generate PDF in the exact format of your sample."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_margins(20, 20, 20)

    # ── Main Title ──
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(0, 0, 0)
    pdf.multi_cell(0, 8, safe(title))
    pdf.ln(6)

    # ── Sections ──
    for section_name in SECTION_NAMES:
        content = sections.get(section_name, "")
        if not content.strip():
            continue

        # Section heading — bold, same size as body
        heading = f"{section_name} ({title})"
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(0, 0, 0)
        pdf.multi_cell(0, 7, safe(heading))
        pdf.ln(2)

        # Section content — normal weight, bullet points preserved
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(30, 30, 30)

        lines = content.split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                continue
            # Add bullet if line doesn't already have one
            if not line.startswith("•") and not line.startswith("-"):
                bullet_line = f"• {line}"
            else:
                bullet_line = line
            pdf.multi_cell(0, 6, safe(bullet_line))

        pdf.ln(5)

    # ── Footer: generation date ──
    from datetime import date
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, safe(f"Document generated on {date.today().strftime('%Y-%m-%d')}."), align="L")

    pdf.output(filepath)


# ─────────────────────────────────────────────────────────
# STEP 4: Duplicate tracking
# ─────────────────────────────────────────────────────────

def load_processed() -> set:
    if os.path.exists(PROCESSED_FILE):
        with open(PROCESSED_FILE) as f:
            return set(json.load(f))
    return set()


def save_processed(processed: set):
    with open(PROCESSED_FILE, "w") as f:
        json.dump(list(processed), f, indent=2)


# ─────────────────────────────────────────────────────────
# STEP 5: Main pipeline
# ─────────────────────────────────────────────────────────

def run_pipeline():
    print("\n" + "=" * 55)
    print("   SCHEME BOT STARTED")
    print("=" * 55)

    processed = load_processed()
    new_count = 0
    skipped = 0

    schemes = get_scheme_links()

    if not schemes:
        print("[Bot] No schemes found.")
        return

    for scheme in schemes:
        title = scheme["title"]
        url   = scheme["url"]
        uid   = hashlib.md5(url.encode()).hexdigest()

        if uid in processed:
            skipped += 1
            continue

        print(f"\n[Processing] {title[:65]}")

        # Scrape detail page
        data = scrape_scheme(url)
        final_title = data.get("title") or title
        sections    = data.get("sections", {})

        # Safe filename
        safe_name = "".join(
            c if c.isalnum() or c in " _-" else "_" for c in final_title
        ).strip().replace(" ", "_")[:80]

        filepath = os.path.join(SAVE_FOLDER, f"{safe_name}.pdf")
        if os.path.exists(filepath):
            filepath = os.path.join(SAVE_FOLDER, f"{safe_name}_{uid[:6]}.pdf")

        try:
            create_pdf(final_title, url, sections, filepath)
            processed.add(uid)
            save_processed(processed)
            new_count += 1
            print(f"  [Saved] {os.path.basename(filepath)}")
        except Exception as e:
            print(f"  [Error] {e}")

        time.sleep(DELAY)

    print("\n" + "=" * 55)
    print(f"  DONE: {new_count} new PDFs | {skipped} skipped")
    print(f"  Folder: {SAVE_FOLDER}")
    print("=" * 55 + "\n")


# ─────────────────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_pipeline()

    scheduler = BackgroundScheduler()
    scheduler.add_job(run_pipeline, "cron", hour=RUN_HOUR, minute=0)
    scheduler.start()

    print(f"[Bot] Will auto-check daily at {RUN_HOUR}:00 AM.")
    print("[Bot] Press Ctrl+C to stop.\n")

    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        scheduler.shutdown()
        print("[Bot] Stopped.")
