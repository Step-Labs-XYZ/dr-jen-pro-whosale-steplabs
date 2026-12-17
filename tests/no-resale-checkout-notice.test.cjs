// Static checks for the wholesale no-resale notice under the cart checkout buttons.
// Run: node --test tests/no-resale-checkout-notice.test.cjs
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = path.join(__dirname, '..');
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const squash = (s) => s.replace(/<[^>]+>/g, '').replace(/\{%-?[\s\S]*?-?%\}/g, ' ').replace(/\s+/g, ' ').trim();

test('notice snippet carries the agreed wording and both links', () => {
  const snippet = read('snippets/c-resale-notice.liquid');
  assert.match(
    squash(snippet),
    /By placing this order you agree to the Wholesale Program Policy and Terms of Service\./
  );
  assert.match(snippet, /href="\{\{ routes\.root_url \}\}#wholesale-program-policy"/);
  assert.match(snippet, /shop\.terms_of_service\.url/);
});

for (const file of ['sections/main-cart.liquid', 'sections/mini-cart.liquid']) {
  test(`${file} renders the notice right after its checkout button`, () => {
    const src = read(file);
    const button = src.search(/<button[^>]*name="checkout"/);
    assert.notEqual(button, -1, 'checkout button still present');
    const after = src.slice(src.indexOf('</button>', button));
    const render = after.indexOf("{%- render 'c-resale-notice' -%}");
    assert.notEqual(render, -1, 'notice rendered after the checkout button');
    assert.ok(render < 400, 'notice sits directly under the button');
  });
}

test('homepage policy section exposes a stable anchor for the link', () => {
  assert.match(read('sections/c-wholesale-policy.liquid'), /id="wholesale-program-policy"/);
});
