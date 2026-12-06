import pytest
from playwright.sync_api import Page, BrowserContext, expect

def test_drag_and_drop(page: Page, context: BrowserContext):
    # Start tracing
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    try:
        page.goto("https://testautomationpractice.blogspot.com/")
        source = page.locator("#draggable")
        target = page.locator("#droppable")
        source.drag_to(target)

        # Verify the drop was successful
        expect(target).to_have_text("Dropped!")
        print("✓ Drag and drop successful!")
        page.wait_for_timeout(5000)
    finally:
        # Stop tracing and export, regardless of pass/fail
        context.tracing.stop(path="trace.zip")