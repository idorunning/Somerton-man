// Serves the static rebuild of wrgoababd.co.uk. Static files come from ./public.
// The old site exposed JSON at extension-less paths such as /api/timeline.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const m = url.pathname.match(/^\/api\/(timeline|evidence|sources|theories)\/?$/);
    if (m) {
      const r = await env.ASSETS.fetch(new URL(`/api/${m[1]}.json`, url));
      return new Response(r.body, { status: r.status, headers: { "content-type": "application/json; charset=utf-8", "access-control-allow-origin": "*" } });
    }
    return env.ASSETS.fetch(request);
  },
};
