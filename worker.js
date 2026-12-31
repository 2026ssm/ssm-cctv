// Runs only for /blog and /sitemap.xml (see run_worker_first in wrangler.jsonc).
// The blog posts live in Soro and load with JavaScript. This gives each post its own
// title, description, address and text in the page itself, and lists every post in the
// sitemap, so search engines see them. If Soro is unreachable, the normal page is served.

const SITE = 'https://ssmcctv.com';
const API = 'https://app.trysoro.com/api/embed/6155fdae-f489-47d9-bc7e-3d5c99271889/articles';
const BRAND = 'ssmcctv.com'; // same ending the Soro script puts on post titles

// Near-duplicate posts: send the old address to the one we keep.
const MERGED = {
  'nvr-versus-dvr': 'nvr-vs-dvr',
  'professional-installation-versus-diy-cameras': 'professional-versus-diy-cameras',
};

const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const postUrl = (slug) => `${SITE}/blog?post=${encodeURIComponent(slug)}`;

// Returns { status, data }; status 0 means Soro could not be reached.
async function soro(path) {
  try {
    const res = await fetch(API + path, { signal: AbortSignal.timeout(4000), cf: { cacheTtlByStatus: { '200-299': 900, '404': 60, '500-599': 0 } } });
    return { status: res.status, data: res.ok ? await res.json() : null };
  } catch {
    return { status: 0, data: null };
  }
}

function jsonLd(data) {
  return `<script type="application/ld+json" id="soro-blog-jsonld">${JSON.stringify(data).replace(/</g, '\\u003c')}</script>`;
}

function rewrite(page, { title, description, url, image, head, body, isPost }) {
  const meta = (value) => ({ element(el) { if (value) el.setAttribute('content', value); } });
  let r = new HTMLRewriter()
    .on('title', { element(el) { el.setInnerContent(title); } })
    .on('link[rel="canonical"]', { element(el) { el.setAttribute('href', url); } })
    .on('meta[property="og:url"]', meta(url))
    .on('meta[property="og:title"]', meta(title))
    .on('meta[name="twitter:title"]', meta(title))
    .on('meta[name="description"]', meta(description))
    .on('meta[property="og:description"]', meta(description))
    .on('meta[name="twitter:description"]', meta(description))
    .on('head', { element(el) { if (head) el.append(head, { html: true }); } })
    .on('#soro-blog', { element(el) { el.setInnerContent(body, { html: true }); } });
  if (isPost) {
    r = r
      .on('meta[property="og:type"]', meta('article'))
      .on('meta[property="og:image"]', meta(image))
      .on('meta[name="twitter:image"]', meta(image))
      // The banner says "Security Insights & News"; the post title is this page's heading.
      .on('h1.page-hero-heading', { element(el) { el.tagName = 'p'; el.setAttribute('class', 'page-hero-heading page-hero-heading-post'); } });
    if (image) r = r.on('meta[property^="og:image:"]', { element(el) { el.remove(); } });
  }
  return r.transform(page);
}

async function blog(request, env, url) {
  const page = await env.ASSETS.fetch(request);
  if (page.status !== 200) return page;

  const slug = url.searchParams.get('post');
  if (slug) {
    if (Object.hasOwn(MERGED, slug)) return Response.redirect(postUrl(MERGED[slug]), 301);
    const { status, data: a } = await soro('/' + encodeURIComponent(slug));
    if (status === 404) {
      return env.ASSETS.fetch(new Request(new URL('/blog-post-not-found', url), { headers: request.headers }));
    }
    if (!a || !a.title) return page;
    const canonical = postUrl(a.slug);
    const posting = {
      '@context': 'https://schema.org', '@type': 'BlogPosting', headline: a.title, description: a.excerpt,
      datePublished: a.isoDate, url: canonical, mainEntityOfPage: canonical, image: a.image || undefined,
      author: { '@type': 'Organization', name: 'Security Systems & More', url: SITE },
      publisher: { '@type': 'Organization', name: 'Security Systems & More', url: SITE },
    };
    return rewrite(page, {
      title: `${a.title} | ${BRAND}`, description: a.excerpt, url: canonical, image: a.image, isPost: true, head: jsonLd(posting),
      body: `<div class="soro-blog"><p><a href="/blog">All Articles</a></p><article><h1>${esc(a.title)}</h1><time datetime="${esc(a.isoDate)}">${esc(a.date)}</time><div>${a.content || ''}</div></article></div>`,
    });
  }

  const n = Math.max(1, parseInt(url.searchParams.get('page'), 10) || 1);
  const { data: list } = await soro(`?page=${n}`);
  if (!list || !Array.isArray(list.articles) || !list.articles.length) return page;
  const pager = Array.from({ length: list.totalPages || 1 }, (_, i) => `<a href="/blog${i ? `?page=${i + 1}` : ''}">Page ${i + 1}</a>`).join(' ');
  return rewrite(page, {
    title: n > 1 ? `Blog, Page ${n} | Security Systems & More` : 'Blog | Security Systems & More',
    url: n > 1 ? `${SITE}/blog?page=${n}` : `${SITE}/blog`,
    body: `<div class="soro-blog">${list.articles.map((a) => `<div><h2><a href="/blog?post=${encodeURIComponent(a.slug)}">${esc(a.title)}</a></h2><p>${esc(a.excerpt)}</p></div>`).join('')}<nav aria-label="Blog pages">${pager}</nav></div>`,
  });
}

async function sitemap(request, env) {
  const base = await env.ASSETS.fetch(request);
  if (base.status !== 200 || request.method !== 'GET') return base;
  const xml = await base.text();
  const headers = new Headers(base.headers);
  headers.delete('etag');
  headers.delete('content-length');
  const posts = [];
  const first = await soro('?page=1');
  if (first.data) {
    const total = Math.min(first.data.totalPages || 1, 40);
    const rest = await Promise.all(Array.from({ length: total - 1 }, (_, i) => soro(`?page=${i + 2}`)));
    for (const { data } of [first, ...rest]) posts.push(...(data?.articles || []));
  }
  const entries = posts
    .filter((a) => a.slug && !Object.hasOwn(MERGED, a.slug))
    .map((a) => `  <url>\n    <loc>${esc(postUrl(a.slug))}</loc>\n    <lastmod>${esc(String(a.isoDate).slice(0, 10))}</lastmod>\n  </url>\n`)
    .join('');
  return new Response(xml.replace('</urlset>', entries + '</urlset>'), { status: 200, headers });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    // Conditional requests would skip the rewrite and reuse an old copy.
    const plain = new Request(request);
    plain.headers.delete('if-none-match');
    plain.headers.delete('if-modified-since');
    const res = url.pathname === '/sitemap.xml' ? await sitemap(plain, env) : url.pathname === '/blog' ? await blog(plain, env, url) : await env.ASSETS.fetch(request);
    if (url.pathname !== '/blog' || res.status !== 200) return res;
    const out = new Response(res.body, res);
    out.headers.delete('etag');
    return out;
  },
};
