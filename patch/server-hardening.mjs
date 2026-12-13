import { timingSafeEqual } from 'node:crypto';

const LOOPBACK = new Set(['127.0.0.1', 'localhost', '[::1]', '::1']);
const equalSecret = (a, b) => {
  const x = Buffer.from(String(a ?? ''));
  const y = Buffer.from(String(b ?? ''));
  return x.length === y.length && timingSafeEqual(x, y);
};
const hostName = (raw = '') => {
  const h = String(raw).trim().toLowerCase();
  if (!h || /[\\s,/@\\\\]/.test(h)) return '';
  return h.startsWith('[') ? h.slice(0, h.indexOf(']') + 1) : h.split(':')[0];
};

export function createServerHardening({
  allowRemote = process.env.OSP_ALLOW_REMOTE === '1',
  accessToken = process.env.OSP_ACCESS_TOKEN ?? '',
  allowedOrigins = [],
  maxRequestsPerMinute = 120,
} = {}) {
  if (allowRemote && accessToken.length < 32) {
    throw new Error('Remote mode requires OSP_ACCESS_TOKEN (minimum 32 characters).');
  }
  const buckets = new Map();
  return (req, res, next) => {
    const host = hostName(req.headers.host);
    if (!host) return res.status(400).json({ error: 'invalid_host_header' });
    const local = LOOPBACK.has(host);
    if (!local && !allowRemote) return res.status(403).json({ error: 'remote_access_disabled' });

    const origin = req.headers.origin;
    if (origin) {
      let parsed;
      try { parsed = new URL(origin); } catch {
        return res.status(403).json({ error: 'invalid_origin' });
      }
      if (parsed.host.toLowerCase() !== String(req.headers.host).toLowerCase()
          && !allowedOrigins.includes(parsed.origin)) {
        return res.status(403).json({ error: 'origin_not_allowed' });
      }
    }
    if (!['GET', 'HEAD', 'OPTIONS'].includes(req.method) && origin) {
      let parsed;
      try { parsed = new URL(origin); } catch {
        return res.status(403).json({ error: 'csrf_origin_rejected' });
      }
      if (parsed.host.toLowerCase() !== String(req.headers.host).toLowerCase()
          && !allowedOrigins.includes(parsed.origin)) {
        return res.status(403).json({ error: 'csrf_origin_rejected' });
      }
    }
    if (!local) {
      const token = String(req.headers.authorization ?? '').replace(/^Bearer\\s+/i, '');
      if (!equalSecret(token, accessToken)) return res.status(401).json({ error: 'authentication_required' });
    }

    const now = Date.now();
    const key = req.ip ?? req.socket?.remoteAddress ?? 'unknown';
    let bucket = buckets.get(key);
    if (!bucket || now - bucket.start >= 60000) {
      bucket = { start: now, count: 0 };
      buckets.set(key, bucket);
    }
    if (++bucket.count > maxRequestsPerMinute) {
      res.setHeader('Retry-After', '60');
      return res.status(429).json({ error: 'rate_limit_exceeded' });
    }
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('Referrer-Policy', 'no-referrer');
    res.setHeader('X-Frame-Options', 'DENY');
    res.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('Content-Security-Policy', "default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'");
    return next();
  };
}
