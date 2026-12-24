-- Perfiles de sala. Solo AÑADE una función: no cambia tablas ni datos.
-- Ejecutar en Supabase ANTES de publicar la web con perfiles.
-- Suma el sí de una persona a un vale pendiente en una sola operación,
-- para que dos personas puedan validar a la vez sin pisarse.
create or replace function public.vale_votar(p_sala text, p_id text, p_who integer)
returns jsonb language sql security definer set search_path to '' as $$
  update public.vales as v
     set doc = jsonb_set(v.doc, '{si}',
           coalesce(v.doc->'si', '{}'::jsonb)
           || jsonb_build_object(p_who::text, (extract(epoch from now()) * 1000)::bigint)),
         updated_at = now()
   where v.id = p_id and v.sala = p_sala and v.doc->>'st' = 'pend'
     and p_who between 0 and 7
  returning v.doc
$$;
revoke all on function public.vale_votar(text, text, integer) from public;
grant execute on function public.vale_votar(text, text, integer) to anon, authenticated;
