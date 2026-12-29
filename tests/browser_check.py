"""Check the app in a real browser, on this computer.

Run it with:  uv run --group browser-tests python tests/browser_check.py

It starts the app, opens it in the Chrome that is already installed (with a new,
empty profile), prints PASS or FAIL for each check, and stops the app at the end.
"""
import csv
import re
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import unquote_plus, urlparse

from playwright.sync_api import Error, sync_playwright

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE = PROJECT / "data" / "sample_statement.csv"
SCREENSHOT = PROJECT / "work" / "browser_check.png"
THIS_COMPUTER = {"localhost", "127.0.0.1", "::1"}
# Streamlit sends its own usage statistics here, such as the browser version.
STREAMLIT_STATISTICS = {"data.streamlit.io", "webhooks.fivetran.com"}
WAIT = 20_000  # milliseconds

# The right answers, from SPEC.md.
UNUSUAL = [
    "Wolt   $21.40",
    "TechWorld Electronics   $489.00",
    "Bolt ride   $63.80",
    "StreamMax Premium   $19.99",
]

results = []


def check(name, test):
    """Run one check. A test returns the problem it found, or nothing if all is well."""
    try:
        problem = test()
    except Error as error:
        problem = str(error).splitlines()[0]
    results.append(not problem)
    print(f"FAIL  {name}: {problem}" if problem else f"PASS  {name}", flush=True)


def start_app():
    """Start the app on a free port. Only this computer can open it."""
    with socket.socket() as free:
        free.bind(("127.0.0.1", 0))
        port = free.getsockname()[1]
    app = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", str(PROJECT / "app.py"),
         "--server.headless", "true", "--server.address", "localhost",
         "--server.port", str(port), "--server.fileWatcherType", "none"],
        cwd=PROJECT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return app, port


def wait_until_ready(app, port):
    for _ in range(60):
        if app.poll() is not None:
            break
        try:
            socket.create_connection(("localhost", port), timeout=1).close()
            return
        except OSError:
            time.sleep(0.5)
    raise RuntimeError("The app did not start.")


def app_connections(app):
    """Return the other computers the app itself is connected to right now."""
    listing = subprocess.run(
        ["lsof", "-a", "-p", str(app.pid), "-iTCP", "-sTCP:ESTABLISHED", "-nP", "-Fn"],
        capture_output=True, text=True,
    ).stdout
    others = re.findall(r"->\[?([^\]\n]+?)\]?:\d+$", listing, re.MULTILINE)
    return {address for address in others if address not in THIS_COMPUTER}


def project_files():
    """Every project file with its size and time, to notice if the app saves something."""
    skip = {".venv", ".git", "__pycache__"}
    return {
        (str(f), f.stat().st_size, f.stat().st_mtime)
        for f in PROJECT.rglob("*")
        if f.is_file() and not skip & set(f.parts)
    }


def watch(page, errors, requests):
    """Write down every error and every request the page makes."""
    page.on("pageerror", lambda e: errors.append(f"page error: {e}"))
    page.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
    page.on("requestfailed", lambda r: errors.append(f"failed request: {r.url} ({r.failure})"))
    page.on("response", lambda r: errors.append(f"{r.status}: {r.url}") if r.status >= 400 else None)
    page.on("request", lambda r: requests.append((r.method, r.url, r.post_data_buffer or b"")))
    page.on("websocket", lambda w: requests.append(("WEBSOCKET", w.url, b"")))


def open_page(page, url):
    page.goto(url)
    page.locator("input[type=file]").wait_for(state="attached", timeout=WAIT)


def wait_for_results(page):
    page.get_by_role("heading", name="All payments").wait_for(timeout=WAIT)
    page.locator("[data-testid=stVegaLiteChart] canvas, [data-testid=stVegaLiteChart] svg").first.wait_for(timeout=WAIT)
    page.locator("[data-testid=stDataFrame] canvas").first.wait_for(timeout=WAIT)
    page.wait_for_timeout(1000)  # let the page finish drawing


def main_text(page):
    return page.locator("[data-testid=stMain]").inner_text()


def too_wide(page):
    """Return each part of the page that scrolls sideways, and by how many pixels.

    The payment list is left out: the app-style skill lets it scroll inside its box.
    """
    return page.evaluate("""() => {
        const found = [];
        for (const e of document.querySelectorAll('*')) {
            const extra = e.scrollWidth - e.clientWidth;
            const scrolls = ['auto', 'scroll'].includes(getComputedStyle(e).overflowX)
                || e === document.scrollingElement;
            if (e.closest('[data-testid=stDataFrame]')) continue;
            if (extra > 0 && e.clientWidth > 0 && scrolls) {
                const part = e.dataset.testid || e.tagName.toLowerCase();
                found.push(`${part} (${extra} pixels)`);
            }
        }
        return [...new Set(found)];
    }""")


def run_checks(browser, app, url):
    errors, requests, contacted = [], [], set()
    page = browser.new_page(viewport={"width": 1200, "height": 2000})
    watch(page, errors, requests)

    def landing_page():
        # The app is one page: the start page is the landing page, and the
        # results that appear on it are the dashboard.
        open_page(page, url)
        if "All payments" in main_text(page):
            return "results show before anything was clicked"
        page.get_by_role("button", name="Try the sample data").click()
        wait_for_results(page)

    def upload():
        open_page(page, url)
        page.locator("input[type=file]").set_input_files(SAMPLE)
        wait_for_results(page)
        contacted.update(app_connections(app))
        text = main_text(page)
        page.screenshot(path=SCREENSHOT, full_page=True)
        expected = ["All payments (42)", "$1,933.68", "Unusual charges (4)", *UNUSUAL]
        missing = [answer for answer in expected if answer not in text]
        return f"not on the page: {missing}" if missing else None

    def phone():
        small = browser.new_page(
            viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True
        )
        watch(small, errors, requests)
        open_page(small, url)
        found = [f"start page: {part}" for part in too_wide(small)]
        small.locator("input[type=file]").set_input_files(SAMPLE)
        wait_for_results(small)
        contacted.update(app_connections(app))
        found += [f"results: {part}" for part in too_wide(small)]
        return ", ".join(found)

    def nothing_sent():
        # The upload itself goes to the app, which runs on this computer.
        if not any("upload_file" in url for _, url, _ in requests):
            return "could not check, because no upload was seen"
        with SAMPLE.open() as file:
            secrets = {row["description"] for row in csv.DictReader(file)}
        secrets |= {SAMPLE.name, "1,933.68", "1933.68"}
        hosts = set(contacted)
        for _, address, body in requests:
            host = urlparse(address).hostname
            if not address.startswith(("http", "ws")) or host in THIS_COMPUTER:
                continue
            hosts.add(host)
            sent = unquote_plus(address) + body.decode("utf-8", "replace")
            if any(secret in sent for secret in secrets):
                return f"text from the statement was sent to {host}"
        if hosts - STREAMLIT_STATISTICS:
            return f"unexpected computers were contacted: {sorted(hosts - STREAMLIT_STATISTICS)}"
        if hosts:
            print(f"NOTE  Streamlit sent usage statistics, without the statement, to: {', '.join(sorted(hosts))}")
        new = {f[0] for f in project_files() - files_before} - {str(SCREENSHOT)}
        return f"files were saved: {sorted(new)}" if new else None

    files_before = project_files()
    check("The landing page leads to the dashboard", landing_page)
    check("Uploading the sample shows 42 payments, $1,933.68 and four unusual charges", upload)
    check("Nothing scrolls sideways at 375 pixels, except inside the payment list", phone)
    check("The statement is not sent to another computer or saved", nothing_sent)
    check("The browser shows no errors", lambda: "; ".join(dict.fromkeys(errors)))


def main():
    app, port = start_app()
    try:
        wait_until_ready(app, port)
        with sync_playwright() as p:
            # channel="chrome" uses the installed Chrome. The profile is new and temporary.
            browser = p.chromium.launch(channel="chrome", headless=True)
            try:
                run_checks(browser, app, f"http://localhost:{port}")
            finally:
                browser.close()
    finally:
        app.terminate()
        try:
            app.wait(timeout=10)
        except subprocess.TimeoutExpired:
            app.kill()
            app.wait()
        print("The app is stopped.")
    print(f"{sum(results)} of {len(results)} checks passed. Screenshot: {SCREENSHOT}")
    return 0 if results and all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
