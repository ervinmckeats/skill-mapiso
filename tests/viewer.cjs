const { chromium } = require('playwright-core')
const assert = require('node:assert/strict')
const path = require('node:path')
const { pathToFileURL } = require('node:url')

async function test() {
  const browser = await chromium.launch({channel: 'chrome'})
  try {
    const page = await browser.newPage({viewport: {width: 1600, height: 1300}})
    const errors = []
    page.on('pageerror', error => errors.push(error))
    await page.context().setOffline(true)
    await page.goto(pathToFileURL(path.resolve(__dirname, '../skills/mapiso/assets/template.html')).href)
    const buttons = page.locator('button')
    for (const index of [1, 2, 0]) {
      await buttons.nth(index).click()
      assert.equal(await page.evaluate(() => active.filter(Boolean).length), [4, 3, 1][index])
    }
    await page.locator('[aria-label="API"]').click()
    assert.equal(await page.evaluate(() => focusNode), 1)
    if (await page.evaluate(() => playing)) await buttons.nth(3).click()
    assert.equal(await page.evaluate(() => playing), false)
    await buttons.nth(4).click()
    await page.evaluate(() => { next = 0 })
    await page.waitForFunction(() => step === 1)
    assert.deepEqual(errors, [])
  } finally {
    await browser.close()
  }
}
test().catch(error => { console.error(error); process.exitCode = 1 })
