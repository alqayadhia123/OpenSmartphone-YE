import { open, readFile, rename, copyFile, unlink } from 'node:fs/promises';
import { dirname, basename, join } from 'node:path';
import { randomUUID } from 'node:crypto';

export class JsonStoreCorruptionError extends Error {
  constructor(filePath, cause) {
    super('Refusing to overwrite unreadable JSON store: ' + filePath, { cause });
    this.name = 'JsonStoreCorruptionError';
  }
}

export async function readJsonStore(filePath, { initialize } = {}) {
  try {
    const raw = await readFile(filePath, 'utf8');
    try { return JSON.parse(raw); }
    catch (cause) { throw new JsonStoreCorruptionError(filePath, cause); }
  } catch (error) {
    if (error?.code === 'ENOENT' && initialize !== undefined) return structuredClone(initialize);
    throw error;
  }
}

export async function writeJsonStore(filePath, value) {
  const dir = dirname(filePath);
  const temp = join(dir, '.' + basename(filePath) + '.' + randomUUID() + '.tmp');
  const backup = filePath + '.bak';
  const payload = JSON.stringify(value, null, 2) + '\\n';
  let handle;
  try {
    JSON.parse(payload);
    handle = await open(temp, 'wx', 0o600);
    await handle.writeFile(payload, 'utf8');
    await handle.sync();
    await handle.close();
    handle = undefined;
    try {
      await readFile(filePath);
      await copyFile(filePath, backup);
    } catch (error) {
      if (error?.code !== 'ENOENT') throw error;
    }
    await rename(temp, filePath);
    try {
      const d = await open(dir, 'r');
      try { await d.sync(); } finally { await d.close(); }
    } catch { /* directory fsync is platform-dependent */ }
  } catch (error) {
    if (handle) await handle.close().catch(() => {});
    await unlink(temp).catch(() => {});
    throw error;
  }
}
