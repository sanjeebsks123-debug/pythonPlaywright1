import pytest
from playwright.sync_api import Page, expect
def test_broken_images(page: Page):
	page.goto("https://the-internet.herokuapp.com/broken_images")
	broken = page.locator("img").evaluate_all(
		"els => els.filter(e => e.naturalWidth === 0).length"
	)
	print(f"Broken images: {broken}")
