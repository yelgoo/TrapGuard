"""Run python test.py with Playwright and Chromium installed."""
from pathlib import Path
import argparse
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parent


def check(browser, url, width, height, capture):
    page = browser.new_page(viewport={"width": width, "height": height})
    errors, requests = [], []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda req: requests.append(req.url))
    page.set_default_timeout(20000)
    page.goto(url)
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(800)
    find = page.locator

    def snap(name):
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        if capture:
            page.screenshot(path=ROOT / "docs" / (name + ".png"))

    snap("landing" if width > 500 else "mobile")
    drill = find("#drills")
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:undefined})")
    page.locator('a[href="#drills"]').first.click()
    expect(drill).to_be_in_viewport()
    for lang in ("en", "de"):
        expect(drill).to_have_attribute("lang", lang)
        for i, correct in enumerate((1, 0, 2)):
            expect(drill.locator("[data-case]").nth(i)).to_have_attribute("aria-pressed", "true")
            for choice in ((correct+1)%3, correct):
                drill.locator("[data-answer]").nth(choice).click()
                expected = ("Good choice", "Gute Wahl") if choice == correct else ("Review your decision", "Entscheidung prüfen")
                expect(drill.locator(".answer")).to_contain_text(expected[lang=="de"])
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            drill.locator("[data-share]").click()
            fragment = "#drills" + ("-de" if lang == "de" else "") + "-" + str(i+1)
            expect(drill.locator("[data-copied]")).to_have_text("https://trapguard.pages.dev/"+fragment)
            page.evaluate("hash => location.hash = hash", fragment)
            expect(drill.locator(".answer")).to_have_count(0)
            expect(drill).to_have_attribute("lang", lang)
            expect(drill.locator("[data-case]").nth(i)).to_have_attribute("aria-pressed", "true")
            drill.locator("[data-answer]").nth(correct).click()
            drill.locator("[data-next]").click()
        drill.locator("[data-lang]").click()
    page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
    sphere = find("canvas").first
    before = sphere.screenshot()
    sphere.click()
    page.wait_for_timeout(220)
    assert before != sphere.screenshot(), "Expected an animated canvas"
    demo = page.get_by_role("button", name="Open demo").first
    demo.click()
    expect(find("#app h1")).to_have_text("Overview")
    snap("dashboard" if width > 500 else "mobile-dashboard")
    find(".tabs button").last.click()
    page.get_by_role("button", name="New trap").click()
    find("#name").fill("Training sample")
    find("#form button").click()
    item = find(".entry").filter(has_text="Training sample").first
    for active in (False, True):
        find("#toggle").click()
        if not find("#toggle").is_visible():
            item.click()
        expect(find("#simulate")).to_have_count(int(active))
    find("#level").select_option(label="Medium")
    find("#simulate").click()
    expect(find("#modal")).to_contain_text("Suggested response")
    snap("alert" if width > 500 else "mobile-alert")
    find("#brief summary").click()
    find("#field-fact").fill("   ")
    expect(find("#download")).to_be_disabled()
    for field in find("#brief textarea").all():
        field.fill("Fictional <sample> & note")
    expect(find("#score")).to_have_text("5 / 5")
    with page.expect_download() as download:
        find("#download").click()
    report = download.value.path().read_text(encoding="utf8")
    assert report.count("Fictional <sample> & note") == 5 and "Training sample" in report
    find("#resolve").click()
    page.reload()
    demo.click()
    find("nav button").last.click()
    item.click()
    expect(find("#resolve")).to_have_text("Reopen alert")
    expect(find("#field-fact")).to_have_value("Fictional <sample> & note")
    find("#resolve").click()
    find("#settings").click()
    find("#reset").click()
    find("#confirm").click()
    find("nav button").nth(1).click()
    expect(item).to_have_count(0)
    assert "Fictional <sample>" not in page.evaluate("localStorage.getItem('trapguard-demo-v1')")
    find("#homeBack").click()
    expect(find("#site")).to_be_visible()
    assert not errors, errors
    assert not [r for r in requests if r.startswith("http") and r != url], requests
    print(width, "PASS")
    page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--browser", help="Path to local Chromium")
    parser.add_argument("--capture", action="store_true")
    parser.add_argument("--url", default=(ROOT / "index.html").as_uri())
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        for size in [(1440, 900), (390, 844)]:
            check(browser, args.url, *size, args.capture)
        browser.close()
