"""Offline browser tests by vbqu."""
import io
import json
import os
import zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def download(selector):
    with page.expect_download() as job:
        page.click(selector)
    return job.value.path().read_bytes()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page(offline=True, viewport={'width': 1230, 'height': 950})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert not errors, errors
    if os.getenv('SCREENSHOT'):
        page.screenshot(path='preview.png', full_page=True)
    page.set_viewport_size({'width': 360, 'height': 800})
    assert page.evaluate('document.body.scrollWidth <= innerWidth')
    page.click('#pause')
    page.fill('#cols', '3')
    assert page.is_disabled('#png')
    page.fill('#cols', '4')
    assert page.is_enabled('#png')
    image = Image.new('RGBA', (18, 8))
    image.putpixel((1, 2), (255, 0, 0, 255))
    image.putpixel((10, 4), (0, 0, 255, 255))
    data = io.BytesIO()
    image.save(data, format='PNG')
    page.fill('#rows', '1')
    page.fill('#cols', '3')
    page.focus('#pad')
    page.keyboard.press('Home')
    page.set_input_files('#file', dict(name='fixture.png', mimeType='image/png', buffer=data.getvalue()))
    page.wait_for_selector('#png:enabled')
    with zipfile.ZipFile(io.BytesIO(download('#zip'))) as z:
        assert z.testzip() is None
        meta = json.loads(z.read('frames.json'))
        assert (meta['offsetX'], meta['offsetY'], meta['count']) == (1, 2, 3)
        out = Image.open(io.BytesIO(z.read('sheet.png')))
        assert out.size == (12, 3)
        assert out.getpixel((0, 0))[0] == out.getpixel((7, 2))[2] == 255
        assert not out.crop((8, 0, 12, 3)).getbbox()
    assert Image.open(io.BytesIO(download('#png'))).size == out.size
    assert not errors, errors
    browser.close()
    print('SpriteTrim passed')
