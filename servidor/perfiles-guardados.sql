-- Lo guardado de cada perfil (config.per) no se pierde si guarda un móvil con una versión anterior de la app,
-- que no conoce ese campo. No cambia tablas ni datos: solo la función que guarda los ajustes.
create or replace function public.sala_config(p_sala text, p_config jsonb)
returns void language plpgsql security definer set search_path to '' as $$
declare v jsonb; d text;
begin
  if pg_column_size(p_config) > 65536 then raise exception 'Demasiados datos'; end if;
  select config into v from public.salas where sala = p_sala for update;
  if not found then raise exception 'No existe esa sala'; end if;
  if not p_config ? 'per' then
    p_config := p_config || jsonb_build_object('per', coalesce(v->'per', '{}'::jsonb));
    -- La versión anterior ha cambiado de perfil: se guarda aquí el que se deja
    if v->>'perfil' is not null and v->>'perfil' is distinct from p_config->>'perfil' then
      d := v->>'perfil';
      p_config := jsonb_set(p_config, array['per', d], jsonb_build_object(
        't', coalesce(v->'per'->d->'t', '[]'::jsonb) || jsonb_build_array(jsonb_build_array(coalesce(v->'desde', '0'::jsonb), coalesce(p_config->'desde', '0'::jsonb))),
        'gana', coalesce(v->'gana', '[]'::jsonb), 'gasta', coalesce(v->'gasta', '[]'::jsonb), 'pareja', coalesce(v->'pareja', '[]'::jsonb),
        'val', coalesce(v->'val', '[]'::jsonb), 'lejos', coalesce(v->'lejos', '[]'::jsonb), 'baja', coalesce(v->'baja', '[]'::jsonb),
        'kids', coalesce(v->'kids', '[]'::jsonb), 'perm', coalesce(v->'perm', '{}'::jsonb)));
    end if;
  end if;
  update public.salas set config = p_config, updated_at = now() where sala = p_sala;
end $$;
