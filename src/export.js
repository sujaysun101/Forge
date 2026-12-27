/**
 * Build a deterministic, filesystem-safe export filename that includes
 * the project name and UTC date (YYYY-MM-DD).
 */
export function formatExportFilename(
  projectName,
  ext = 'stl',
  date = new Date()
) {
  const safeBase = String(projectName ?? '')
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 64) || 'forge-project';

  const safeExt = String(ext ?? 'stl')
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]/g, '') || 'stl';

  const parsed = date instanceof Date ? date : new Date(date);
  const isoDate = Number.isNaN(parsed.getTime())
    ? new Date().toISOString().slice(0, 10)
    : parsed.toISOString().slice(0, 10);

  return `${safeBase}-${isoDate}.${safeExt}`;
}
