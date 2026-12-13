// Language on entry: the browser's preferred language picks German or English,
// a click on the DE/EN switch is remembered and always wins, /de/ links are never redirected.
// Runs only for the paths listed in dist/_routes.json (built by build.py).
import { GERMAN_FOR_ENGLISH } from '../lang_routes.js';

const COOKIE = 'onpath_lang';
const ONE_YEAR = 60 * 60 * 24 * 365;

export function preferredLanguage(header) {
  if (!header) return 'en';
  const ranked = header.split(',').map((part, index) => {
    const [tag, ...params] = part.trim().split(';');
    const q = params.map((p) => p.trim()).find((p) => p.startsWith('q='));
    const weight = q ? Number.parseFloat(q.slice(2)) : 1;
    return { lang: tag.trim().toLowerCase().split('-')[0], weight: Number.isNaN(weight) ? 0 : weight, index };
  }).filter((entry) => entry.weight > 0)
    .sort((a, b) => b.weight - a.weight || a.index - b.index);
  const first = ranked.find((entry) => entry.lang === 'de' || entry.lang === 'en');
  return first ? first.lang : 'en';
}

export function chosenLanguage(cookieHeader) {
  const match = (cookieHeader || '').match(/(?:^|;\s*)onpath_lang=(de|en)(?:;|$)/);
  return match ? match[1] : null;
}

function withSlash(path) {
  return path.endsWith('/') ? path : path + '/';
}

function redirect(location, extraHeaders = {}) {
  return new Response(null, {
    status: 302,
    headers: {
      Location: location,
      'Cache-Control': 'private, no-store',
      Vary: 'Accept-Language, Cookie',
      ...extraHeaders,
    },
  });
}

export async function onRequest(context) {
  const { request, next } = context;
  if (request.method !== 'GET' && request.method !== 'HEAD') return next();
  const url = new URL(request.url);

  // An explicit click on the language switch: remember it, then show the clean address.
  const picked = url.searchParams.get('lang');
  if (picked === 'de' || picked === 'en') {
    url.searchParams.delete('lang');
    return redirect(url.pathname + url.search + url.hash, {
      'Set-Cookie': `${COOKIE}=${picked}; Path=/; Max-Age=${ONE_YEAR}; SameSite=Lax; Secure`,
    });
  }

  const german = GERMAN_FOR_ENGLISH[withSlash(url.pathname)];
  if (!german) return next();

  const language = chosenLanguage(request.headers.get('Cookie'))
    || preferredLanguage(request.headers.get('Accept-Language'));
  if (language === 'de') return redirect(german + url.search);

  const response = await next();
  const headers = new Headers(response.headers);
  headers.append('Vary', 'Accept-Language, Cookie');
  return new Response(response.body, { status: response.status, statusText: response.statusText, headers });
}
