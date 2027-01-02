"""Optional end-to-end synthetic demo smoke test. Start npm run dev first.
Requires Python playwright and a Chromium browser (CHROMIUM_PATH may override).
"""
import os
from playwright.sync_api import sync_playwright, expect

base = os.getenv("DEMO_URL", "http://127.0.0.1:3000")
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--no-sandbox"])
    page = browser.new_page(viewport={"width":int(os.getenv("WIDTH","1440")),"height":960})
    page.set_default_timeout(25000)
    def snap(name,selector):
        if os.getenv("SHOTS"):
            page.locator(selector).first.screenshot(path=os.environ["SHOTS"]+"/"+name+".png")
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(base, wait_until="networkidle", timeout=120000)
    def button(text):
        return page.get_by_role("button", name=text, exact=True)
    def role(text):
        page.get_by_role("navigation",name="Demo role switch").get_by_role("button",name=text).click()
    def field(label,text):
        page.locator("label.field").filter(has=page.get_by_text(label,exact=True)).locator("input,textarea").fill(text)
    def click(text):
        button(text).click()
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),text
    expect(page.get_by_role("heading",name="Your care journey")).to_be_visible()
    page.get_by_label("Simulate guardian link verification").check()
    click("Register child")
    # Consent grant within the scope row
    page.locator(".consent").filter(has=page.get_by_text("Care",exact=True)).get_by_role("button",name="Grant").click()
    snap("consent",".consent >> xpath=..")
    click("Load fictional sample")
    snap("intake",'section.card:has-text("Intake & illustrative")')
    page.get_by_label("Follow-up report missing").uncheck()
    page.get_by_label("Flag for urgent review (simulation)").check()
    page.get_by_label("Pause worker for testing").check()
    click("Submit intake")
    role("Clinical coordinator")
    click("Start mock worker");click("Simulate failure")
    click("Book assessment")
    expect(page.get_by_role("status")).to_contain_text("Resolve missing items")
    role("Clinician")
    field("Action taken (fictional)","Fictional escalation reviewed")
    click("Record clinician action")
    role("Clinical coordinator");click("Book assessment")
    expect(page.get_by_text("Booked: 2027-01-05 10:00 PKT (demo)")).to_be_visible()
    role("Clinician")
    field("Clinician assessment / source review","Manual fictional record review")
    click("Record evidence review")
    field("Reason / signed demo outcome","Fictional referral")
    click("Refer onward")
    expect(button("Refer onward")).to_have_count(0)
    expect(button("Prepare simulated draft")).to_have_count(0)
    assert not errors, errors
    browser.close()
print("PASS: urgent block, failure, manual review, onward referral")
