-- Guias práticos e as suas versões (spec 002, D-006).

-- Um guia é um item do catálogo do seg-social.pt.
create table guides (
  id        bigint generated always as identity primary key,
  fonte_id  text not null unique,   -- id do item na API; sobrevive a uploads novos
  codigo    text,                   -- 7013, N35J, 3012A, sempre em maiúsculas; nulo se não houver
  titulo    text not null,
  tipo      text not null check (tipo in ('guia', 'faq'))
);
-- Um código só pode pertencer a um guia: se o site trocar os ids, falha alto em vez de duplicar.
create unique index guides_codigo_key on guides (codigo) where codigo is not null;

-- Cada PDF diferente (por hash) de um guia é uma versão.
create table guide_versions (
  id            bigint generated always as identity primary key,
  guide_id      bigint not null references guides (id),
  versao        text,               -- texto: "4.2" e "4.20" são versões diferentes
  publicado_em  date,               -- da ficha técnica; nulo se não houver dia completo
  sha256        text not null check (sha256 ~ '^[0-9a-f]{64}$'),
  url           text not null,      -- url de onde veio; muda a cada upload no site
  storage_key   text not null,
  valid_from    timestamptz not null default now(),
  valid_to      timestamptz,
  -- >= e não >: numa só transação o now() é constante (fecho e abertura no mesmo instante).
  check (valid_to is null or valid_to >= valid_from)
);
-- No máximo uma versão em vigor por guia (e é o índice da pesquisa "versão atual").
create unique index guide_versions_em_vigor on guide_versions (guide_id) where valid_to is null;

-- No Supabase, as tabelas em public ficam expostas pela API REST: RLS sem políticas = ninguém lê.
-- O backend liga-se diretamente ao Postgres como dono das tabelas e não é afetado.
alter table guides enable row level security;
alter table guide_versions enable row level security;
