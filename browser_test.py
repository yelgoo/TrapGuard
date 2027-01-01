"""Browser checks: python browser_test.py [path-to-chromium]"""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=sys.argv[1] if len(sys.argv)>1 else None)
    for size, lang in [(360, "de"), (1300, "en")]:
        p = browser.new_page(viewport={"width": size, "height": 800})
        errors = []
        p.set_default_timeout(3000)
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.on("request", lambda r: errors.append(r.url) if r.url.startswith("http") else None)
        p.goto((root/"studio.html").as_uri()+"?lang="+lang)
        p.locator("#options button").first.click()
        assert "0/1" in p.inner_text("#result")
        p.locator("#options button").nth(1).click()
        assert "1/1" in p.inner_text("#result")
        p.click("#teamToggle")
        votes=p.locator("#votes input")
        votes.first.fill("2")
        votes.nth(1).fill("3")
        assert "(5)" in p.inner_text("#result .votes")
        votes.last.fill("-1")
        assert p.is_disabled("#print")
        votes.last.fill("0")
        assert not p.is_disabled("#print")
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        p.emulate_media(media="print")
        assert p.locator("#result .votes").is_visible() and not p.locator("#team").is_visible()
        p.emulate_media(media="screen")
        assert p.pdf().startswith(b"%PDF")
        p.click("#clearVotes")
        assert "(0)" in p.inner_text("#tally") and not p.inner_text("#result .votes")
        p.click("summary")
        p.set_input_files("#file", {"name":"invalid.json","mimeType":"application/json","buffer":b"{}"})
        assert p.inner_text("#error")
        p.locator("#fields input").first.fill("<img src=x>")
        with p.expect_download() as download:
            p.click("#save")
        p.reload()
        p.click("summary")
        p.set_input_files("#file", download.value.path())
        p.wait_for_function('document.querySelector("h1").textContent === "<img src=x>"')
        assert p.inner_text("h1")=="<img src=x>" and not p.locator("img").count()
        p.click("summary")
        p.locator("#fields input").first.fill("Test")
        p.click("#apply")
        assert p.inner_text("h1")=="Test"
        assert p.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        assert not errors, errors
        print(lang, size, "PASS")
        p.close()
    browser.close()
