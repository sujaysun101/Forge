import test from 'node:test';
import assert from 'node:assert/strict';
import { formatExportFilename } from '../src/export.js';

test('formats project name, UTC date, and extension deterministically', () => {
  const d = new Date('2026-12-27T18:30:00Z');
  assert.equal(
    formatExportFilename('Motor Bracket v2!', 'STL', d),
    'motor-bracket-v2-2026-12-27.stl'
  );
});

test('falls back safely for empty names and unusual extensions', () => {
  const d = new Date('2026-12-27T00:00:00Z');
  assert.equal(formatExportFilename('   ', '.json', d), 'forge-project-2026-12-27.json');
  assert.equal(formatExportFilename(null, '', d), 'forge-project-2026-12-27.stl');
});

test('truncates very long project names to 64 chars', () => {
  const d = new Date('2026-12-27T00:00:00Z');
  const out = formatExportFilename('a'.repeat(100), 'stl', d);
  assert.equal(out, `${'a'.repeat(64)}-2026-12-27.stl`);
});
