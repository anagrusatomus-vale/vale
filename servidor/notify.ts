// Vale! · avisa a quien tiene que validar cuando alguien pide un vale (en el idioma de cada móvil)
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const H = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Content-Type": "application/json" };

async function keys() {
  const { data } = await sb.from("push_keys").select("public,private").eq("id", 1).maybeSingle();
  if (data) return data;
  const k = webpush.generateVAPIDKeys();
  await sb.from("push_keys").insert({ id: 1, public: k.publicKey, private: k.privateKey });
  const { data: d } = await sb.from("push_keys").select("public,private").eq("id", 1).single();
  return d!;
}

// Traducciones: se leen del i18n.js publicado, para no tener dos diccionarios
let DICT: Record<string, [string, string]> | null = null;
async function dict() {
  if (DICT) return DICT;
  try {
    const t = await (await fetch("https://anagrusatomus-vale.github.io/vale/i18n.js")).text();
    DICT = JSON.parse(t.match(/const DICT=(\{.*?\});\n/s)![1]);
  } catch (_) { DICT = {}; }
  return DICT!;
}
const tr = (d: Record<string, [string, string]>, s: string, l: string) => {
  if (l === "es" || !s) return s;
  const m = String(s).match(/^Persona (\d+)$/);
  if (m) return (l === "en" ? "Person " : "Personne ") + m[1];
  return d[s] ? d[s][l === "en" ? 0 : 1] : s;
};
const TXT: Record<string, { title: string; pareja: string; gasta: string; gana: string }> = {
  es: { title: "¡Te piden un vale!", pareja: "{w} ha girado la ruleta: {a} ({p} pts cada uno)", gasta: "{w} quiere gastar {p} pts en {a}", gana: "{w} quiere ganar {p} pts por {a}" },
  en: { title: "Someone wants a voucher!", pareja: "{w} spun the wheel: {a} ({p} pts each)", gasta: "{w} wants to spend {p} pts on {a}", gana: "{w} wants to earn {p} pts for {a}" },
  fr: { title: "On te demande un bon !", pareja: "{w} a fait tourner la roue : {a} ({p} pts chacun)", gasta: "{w} veut dépenser {p} pts pour {a}", gana: "{w} veut gagner {p} pts pour {a}" },
};

// Misma regla que votantes() en index.html
// deno-lint-ignore no-explicit-any
function valida(c: any, v: any, i: number) {
  if (i === v.who || (c.baja || []).includes(i) || v.si?.[i]) return false;
  if (c.perfil === "familia") return (c.val || []).includes(i);
  if (c.perfil === "piso") {
    const dentro = [v.who, ...(v.with || [])], resto = (c.names || []).filter((_: string, k: number) => !dentro.includes(k) && !(c.baja || []).includes(k));
    return !(c.lejos || []).includes(i) && (!dentro.includes(i) || !resto.length);
  }
  return true;
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: H });
  try {
    const k = await keys();
    if (req.method === "GET") return new Response(JSON.stringify({ publicKey: k.public }), { headers: H });
    const body = await req.json();
    const rec = body.record;
    if (body.type !== "INSERT" || !rec?.doc || rec.doc.st !== "pend") return new Response(JSON.stringify({ skip: true }), { headers: H });
    const v = rec.doc;
    const { data: s } = await sb.from("salas").select("config").eq("sala", rec.sala).maybeSingle();
    const c = s?.config || {}, names = c.names || ["Persona 1", "Persona 2"];
    const d = await dict();
    const msg = (l: string) => {
      const T = TXT[l] || TXT.es, w = names[v.who] ? tr(d, names[v.who], l) : (l === "en" ? "Someone" : l === "fr" ? "Quelqu’un" : "Alguien");
      const t = v.t === "pareja" ? "pareja" : v.t === "gasta" ? "gasta" : "gana";
      return { title: T.title, body: T[t].replace("{w}", w).replace("{p}", String(v.pts)).replace("{a}", tr(d, v.act, l)) };
    };
    webpush.setVapidDetails("https://anagrusatomus-vale.github.io/vale/", k.public, k.private);
    const { data: subs } = await sb.from("push_subs").select("endpoint,sub,who").eq("sala", rec.sala).neq("who", v.who);
    let sent = 0;
    for (const x of (subs || []).filter((x) => valida(c, v, x.who))) {
      try {
        await webpush.sendNotification(x.sub, JSON.stringify({ ...msg(x.sub?.lang || "es"), url: "./#bolsa", tag: v.id }));
        sent++;
      } catch (e) {
        const code = (e as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) await sb.from("push_subs").delete().eq("endpoint", x.endpoint);
      }
    }
    return new Response(JSON.stringify({ sent }), { headers: H });
  } catch (e) {
    return new Response(JSON.stringify({ error: String((e as Error)?.message || e) }), { status: 500, headers: H });
  }
});
