"""Optional Playwright smoke test for a running synthetic demo. No live calls."""
import os
from playwright.sync_api import sync_playwright
url = os.environ.get('VIVA_TEST_URL', 'http://127.0.0.1:3000')
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    page.get_by_text('Every answer has context.').wait_for()
    assert 'DEMO' in page.locator('#mode').inner_text()
    page.get_by_role('button', name='Open evidence ledger').click()
    page.get_by_role('row').filter(has_text='Arjun Mehta').get_by_role('button', name='Review →').click()
    page.get_by_text('Question-scoped evidence').wait_for()
    page.get_by_role('button', name='Locate candidate statement').first.click()
    assert page.locator('.turn.highlight').count() == 1
    page.get_by_role('button', name='04 Rehearsal room').click()
    for name in ['Yes, speaking', 'Available', 'Consent', 'Correct to Indore', '30 days', 'Switch language', 'Substantive answer', 'Substantive answer']:
        page.get_by_role('button', name=name, exact=True).click()
    assert page.get_by_text('Primary questions completed: 1 / 4').is_visible()
    page.get_by_role('button', name='End interview').click()
    assert page.get_by_text('Candidate ended call', exact=True).is_visible()
    page.get_by_role('button', name='05 QA & readiness').click()
    page.get_by_label('English recording obtained').check()
    page.reload()
    page.get_by_role('button', name='05 QA & readiness').click()
    assert page.get_by_label('English recording obtained').is_checked()
    page.get_by_label('English recording obtained').uncheck()
    page.set_viewport_size({'width': 390, 'height': 844})
    page.get_by_role('button', name='01 Overview').click()
    page.get_by_text('Every answer has context.').wait_for()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'Mobile overflow'
    assert not errors, errors
    browser.close()
print('Browser smoke checks passed')
