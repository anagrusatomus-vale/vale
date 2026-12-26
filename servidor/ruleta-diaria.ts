// Vale! · aviso diario: ruleta (pareja, piso y salas sin perfil) o reto sorpresa (hijos), y aviso al empezar cada semana temática.
// La pareja no recibe el de la semana temática: no tiene ranking.
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const H = { "Content-Type": "application/json" };
type Txt = Record<string, { title: string; body: string }>;

const hoy = () => new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Madrid", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());

const RULETA: Txt = {
  es: { title: "¡Tu ruleta del día está lista!", body: "Gira y prueba suerte: puedes ganar hasta 10 puntos… o perder hasta 5." },
  en: { title: "Your daily wheel is ready!", body: "Spin and try your luck: win up to 10 points… or lose up to 5." },
  fr: { title: "Ta roue du jour est prête !", body: "Tourne et tente ta chance : gagne jusqu’à 10 points… ou perds-en jusqu’à 5." },
};
const BALANZA: Txt = {
  es: { title: RULETA.es.title, body: "Gira y os saldrá un plan para los dos." },
  en: { title: RULETA.en.title, body: "Spin it and get a plan for the two of you." },
  fr: { title: RULETA.fr.title, body: "Tourne-la et découvrez une idée à deux." },
};
const RETO: Txt = {
  es: { title: "¡Tienes un reto sorpresa!", body: "Destápalo: hoy hay una tarea que vale el doble." },
  en: { title: "You have a surprise challenge!", body: "Reveal it: one task is worth double today." },
  fr: { title: "Tu as un défi surprise !", body: "Découvre-le : une tâche compte double aujourd’hui." },
};

// Inicio de cada semana temática (mes*100+día, hora de Madrid): aviso especial ese día
const TEMAS: Record<number, Txt> = {
  1220: {
    es: { title: "🎄 ¡Empieza la Semana de Navidad!", body: "Vale! se viste de fiesta. Quien más puntos gane hasta el domingo se lleva la estrella." },
    en: { title: "🎄 Christmas week starts!", body: "Vale! is dressed up. Whoever earns the most points by Sunday wins the star." },
    fr: { title: "🎄 La semaine de Noël commence !", body: "Vale! se pare pour la fête. Celui qui gagne le plus de points d’ici dimanche remporte l’étoile." },
  },
  1229: {
    es: { title: "🥂 ¡Empieza la Semana de Fin de Año!", body: "Último reto del año: quien más puntos gane hasta el domingo se lleva la corona de Año Nuevo." },
    en: { title: "🥂 New Year’s week starts!", body: "Last challenge of the year: whoever earns the most points by Sunday wins the New Year crown." },
    fr: { title: "🥂 La semaine du Nouvel An commence !", body: "Dernier défi de l’année : celui qui gagne le plus de points d’ici dimanche remporte la couronne." },
  },
  701: {
    es: { title: "🌴 ¡Empieza el verano en Vale!", body: "Palmeras y retos semanales: quien más puntos gane hasta el domingo se lleva el helado de oro." },
    en: { title: "🌴 Summer starts in Vale!", body: "Palm trees and weekly challenges: whoever earns the most points by Sunday wins the golden ice cream." },
    fr: { title: "🌴 L’été commence dans Vale !", body: "Palmiers et défis hebdo : celui qui gagne le plus de points d’ici dimanche remporte la glace d’or." },
  },
};

Deno.serve(async () => {
  try {
    const dia = hoy();
    // Una sola tanda de avisos al día, aunque alguien llame a la función varias veces
    const { error: dup } = await sb.from("ruleta_aviso").insert({ dia });
    if (dup) return new Response(JSON.stringify({ skip: "ya enviado hoy" }), { headers: H });
    const { data: k } = await sb.from("push_keys").select("public,private").eq("id", 1).maybeSingle();
    if (!k) return new Response(JSON.stringify({ skip: "sin claves" }), { headers: H });
    webpush.setVapidDetails("https://anagrusatomus-vale.github.io/vale/", k.public, k.private);

    const { data: salas } = await sb.from("salas").select("sala,config");
    const C = new Map((salas || []).map((s) => [s.sala, s.config || {}]));
    // Quién ha girado ya hoy (desde hace 20 horas) no recibe aviso
    const desde = Date.now() - 20 * 3600 * 1000;
    const { data: tiradas } = await sb.from("vales").select("sala,doc").eq("doc->>t", "ruleta");
    const ya = new Set((tiradas || []).filter((r) => Number(r.doc?.at) >= desde).map((r) => r.sala + "|" + r.doc.who));
    // En pareja hay una sola tirada para los dos: si ya ha girado una persona, no se avisa a ninguna
    const { data: dos } = await sb.from("vales").select("sala,doc").eq("doc->>rul", "1");
    const yaDos = new Set((dos || []).filter((r) => Number(r.doc?.at) >= desde).map((r) => r.sala));
    const { data: subs } = await sb.from("push_subs").select("endpoint,sub,sala,who");
    let sent = 0;
    const manda = async (x: { endpoint: string; sub: { lang?: string } }, T: Txt, url: string, tag: string) => {
      try {
        // deno-lint-ignore no-explicit-any
        await webpush.sendNotification(x.sub as any, JSON.stringify({ ...(T[x.sub?.lang || "es"] || T.es), url, tag }));
        sent++;
      } catch (e) {
        const code = (e as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) await sb.from("push_subs").delete().eq("endpoint", x.endpoint);
      }
    };
    const T = TEMAS[Number(dia.slice(5, 7)) * 100 + Number(dia.slice(8, 10))];
    for (const x of subs || []) {
      const c = C.get(x.sala) || {};
      if ((c.baja || []).includes(x.who)) continue;
      if (c.perfil === "familia" && (c.val || []).includes(x.who)) continue; // quien valida no juega
      if (T && c.perfil !== "pareja") await manda(x, T, "./", "tema-" + dia);
      if (c.perfil === "familia") await manda(x, RETO, "./#ruleta", "ruleta-" + dia);
      else if (c.perfil === "pareja" ? !yaDos.has(x.sala) : !ya.has(x.sala + "|" + x.who)) await manda(x, c.perfil === "pareja" ? BALANZA : RULETA, "./#ruleta", "ruleta-" + dia);
    }
    return new Response(JSON.stringify({ dia, sent }), { headers: H });
  } catch (e) {
    return new Response(JSON.stringify({ error: String((e as Error)?.message || e) }), { status: 500, headers: H });
  }
});
