"""Local demo only. Verify role layout, progress, report import and access across profiles."""
from playwright.sync_api import sync_playwright, expect
import os

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),args=["--no-sandbox"])
    p = browser.new_page()
    p.set_default_timeout(9000)
    errors = []
    p.on("pageerror", lambda exc: errors.append(str(exc)))
    p.goto(os.getenv("DEMO_URL", "http://127.0.0.1:3000"), wait_until="networkidle")
    def button(name):
        return p.get_by_role("button", name=name, exact=True)
    def choose(name):
        button(name).click()
    for width in (320,390,768,1024,1440):
        p.set_viewport_size({"width":width,"height":890})
        assert p.evaluate("""() => {
            const rects=Array.from(document.querySelectorAll("nav button"), b=>b.getBoundingClientRect());
            return rects.length===6 && rects.every((a,i)=>a.right<=innerWidth && !rects.slice(i+1).some(b=>a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top)) && document.documentElement.scrollWidth<=innerWidth;
        }"""), width
    p.set_viewport_size({"width":390,"height":844})
    p.get_by_label("Demo case").select_option("DEMO-EP-004")
    choose("Patient")
    choose("I need help")
    expect(p.get_by_text("Help requested for this activity.",exact=False)).to_be_visible()
    choose("Therapist / counselor")
    p.get_by_label("Chart period").select_option("30")
    expect(p.locator(".bars > div")).to_have_count(30)
    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
    choose("Administrator")
    staff=p.get_by_role("combobox",name="Therapist / counselor",exact=True)
    staff.select_option("")
    choose("Therapist / counselor")
    expect(p.get_by_role("heading",name="Case unavailable")).to_be_visible()
    choose("Administrator")
    staff.select_option("Usman · T02")
    choose("Therapist / counselor")
    expect(p.get_by_label("Chart plan")).to_be_visible()
    choose("New case")
    p.get_by_label("Demo child name").fill("New fictional profile")
    p.get_by_label("Simulate guardian link verification").check()
    button("Register child").focus()
    p.keyboard.press("Enter")
    p.locator(".consent").first.get_by_role("button",name="Grant").click()
    choose("Load fictional sample")
    with p.expect_download() as download:
        p.get_by_text("Download sample TXT",exact=False).click()
    report=download.value.path()
    p.get_by_label("Fictional report file").set_input_files({"name":"DEMO-REPORT-11.txt","mimeType":"text/plain","buffer":report.read_bytes()})
    choose("Apply to intake")
    expect(p.get_by_label("Report reference",exact=True)).to_have_value("DEMO-REPORT-11")
    choose("Submit intake")
    choose("Clinical coordinator")
    expect(p.get_by_text("Intake job ready",exact=True)).to_be_visible(timeout=15000)
    p.locator(".pipeline button").nth(3).click()
    expect(p.get_by_text("No outstanding checklist items.")).to_be_visible()
    choose("Book assessment")
    choose("Clinician")
    p.locator(".pipeline button").nth(2).click()
    expect(p.get_by_text("0 of 3 findings reviewed")).to_be_visible()
    p.get_by_label("Demo case").select_option("DEMO-EP-001")
    expect(p.get_by_role("heading",name="Case unavailable")).to_be_visible()
    p.reload(wait_until="networkidle")
    p.get_by_label("Demo case").select_option("DEMO-EP-005")
    expect(p.locator(".plan-head").first).to_be_visible()
    assert not errors,errors
    browser.close()
print("PASS: navigation at five widths, activity help, 30-day chart, per-role removal and reassignment, keyboard, TXT import, T3/T4, new profile isolation and reload")
