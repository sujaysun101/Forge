import assert from 'node:assert/strict';
import test from 'node:test';
import { formatExportFilename } from '../src/export.js';

test('formatExportFilename sanitizes project names and extensions', () => {
  const dt = new Date('2026-12-30T12:00:00Z');
  assert.equal(
    formatExportFilename('My ../../Bracket #1!', 'stl!', dt),
    'my-bracket-1-2026-12-30.stl',
  );
  assert.equal(formatExportFilename('   ', '', dt), 'forge-project-2026-12-30.stl');
});

test('formatExportFilename truncates long names and falls back on invalid dates', () => {
  const out = formatExportFilename('a'.repeat(120), 'step', 'not-a-date');
  assert.match(out, /^a{64}-\d{4}-\d{2}-\d{2}\.step$/);
});
