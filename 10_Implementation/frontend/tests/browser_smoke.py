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
    click("Submit intake")
    role("Clinical coordinator")
    click("Queue document job");click("Start mock worker");click("Finish simulation")
    expect(page.locator("p").filter(has_text="No toe walking or hand flapping.")).to_be_visible()
    snap("evidence",'section.card:has-text("AI Clinical Coordinator")')
    click("Book assessment")
    snap("block",".notice")
    expect(page.get_by_role("status")).to_contain_text("Resolve missing items")
    click("Request information")
    snap("queue",'section.card:has-text("Referral queue")')
    role("Parent / caregiver")
    field("Missing item response","DEMO-REPORT-02");click("Submit response")
    role("Clinical coordinator")
    click("Queue document job");click("Start mock worker");click("Finish simulation");click("Book assessment")
    expect(page.get_by_text("Booked: 2027-01-05 10:00 PKT (demo)")).to_be_visible()
    role("Clinician")
    field("Clinician assessment / source review","Fictional source review")
    click("Record evidence review")
    field("Reason / signed demo outcome","Fictional clinician-signed outcome")
    snap("decision",'section.card:has-text("Clinical assessment & decision")')
    click("Sign fictional ASD outcome")
    field("Draft or revision reason","Example plan demo")
    click("Prepare simulated draft")
    snap("draft",".draft")
    role("Parent / caregiver")
    expect(page.get_by_text("No approved care plan is available.",exact=False)).to_be_visible()
    role("Clinician");click("Approve and release v1")
    role("Clinical coordinator");click("Send task reminder")
    role("Patient")
    snap("activity",'section.card:has-text("My approved activity")')
    field("Activity observation","Completed fictional activity");click("Record activity")
    role("Therapist / counselor");field("Session observation","Fictional session recorded");click("Record session")
    snap("progress",'section.card:has-text("Progress review")')
    field("Progress and exception review note","Fictional trend review");click("Record trend review")
    role("Clinician");page.get_by_label("Example content library").select_option("DEMO-LIB-02")
    field("Draft or revision reason","Fictional follow-up reason");click("Prepare simulated draft");click("Approve and release v2")
    expect(page.get_by_text("v1 · Choose a favourite picture",exact=True)).to_be_visible()
    expect(page.get_by_text("v2 · Share a picture choice",exact=True)).to_be_visible()
    snap("history",'section.card:has-text("Care planning & revision")')
    role("Administrator")
    snap("audit",".audit")
    expect(page.get_by_text("clinician · Clinician approved plan v2",exact=True)).to_be_visible()
    page.reload(wait_until="networkidle")
    role("Parent / caregiver");expect(page.get_by_text("Approved · v2",exact=True)).to_be_visible()
    snap("path",".journey")
    # Responsive layout check, not a full mobile usability/assistive technology assessment.
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Mobile horizontal overflow"
    expect(page.get_by_role("heading",name="Your care journey")).to_be_visible()
    page.reload(wait_until="networkidle")
    page.get_by_role("button",name="Withdraw",exact=True).click()
    expect(page.get_by_text("Approved · v2",exact=True)).to_have_count(0)
    role("Clinician")
    expect(page.get_by_role("heading",name="Case unavailable")).to_be_visible()
    assert not errors, errors
    if os.getenv("DEMO_SCREENSHOT"):
        page.screenshot(path=os.environ["DEMO_SCREENSHOT"],full_page=True)
    browser.close()
print("PASS: full browser care journey, gap rejection, draft hidden, two plan versions, audit, reload, mobile width; no page errors")
