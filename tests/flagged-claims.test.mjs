import assert from 'node:assert/strict';
import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

// Lines the client asked to remove, plus their close variations.
// Alternate templates, test variants, disabled sections and schema defaults count too:
// any of them can be published from the theme editor without a code change.
const FLAGGED = [
  /stronger than (?:a )?(?:prescription|rx)/i,
  /cavity protection without fluoride/i,
  /(?:same|equivalent|double the|same level of) cavity protection/i,
  /replaces (?:rx )?5,?000 ?ppm/i,
  /alternative to (?:prescription[- ]strength|5,?000 ?ppm)/i,
  /more effective than 5,?000 ?ppm/i,
  /clinically proven (?:ingredients )?to outperform/i,
  /as effective as fluoride in protecting/i,
];

const files = ['templates', 'sections', 'snippets', 'blocks', 'config', 'locales'].flatMap((dir) => {
  try {
    return readdirSync(join(root, dir), { recursive: true, withFileTypes: true })
      .filter((entry) => entry.isFile() && /\.(?:json|liquid)$/.test(entry.name))
      .map((entry) => join(entry.parentPath, entry.name));
  } catch (error) {
    if (error.code === 'ENOENT') return [];
    throw error;
  }
});

test('flagged claim lines are absent from every theme file', () => {
  assert.ok(files.length > 100, 'theme files were scanned');
  const found = [];
  for (const file of files) {
    const text = readFileSync(file, 'utf8').replace(/<[^>]+>/g, '').replace(/(?:&nbsp;|\s)+/g, ' ');
    for (const pattern of FLAGGED) {
      if (pattern.test(text)) found.push(`${relative(root, file)}: ${pattern}`);
    }
  }
  assert.deepEqual(found, []);
});

test('every template keeps valid JSON and a consistent block order', () => {
  for (const file of files.filter((name) => relative(root, name).startsWith('templates') && name.endsWith('.json'))) {
    const template = JSON.parse(readFileSync(file, 'utf8').replace(/^\s*\/\*[\s\S]*?\*\//, ''));
    for (const [id, section] of Object.entries(template.sections ?? {})) {
      for (const blockId of section.block_order ?? []) {
        assert.ok(section.blocks?.[blockId], `${relative(root, file)} ${id}: missing block ${blockId}`);
      }
    }
  }
});
