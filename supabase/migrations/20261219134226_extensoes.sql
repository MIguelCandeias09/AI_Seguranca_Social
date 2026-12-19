-- pgvector: guardar embeddings e pesquisar por semelhança (spec 004).
create extension if not exists vector with schema extensions;

-- unaccent: "pensão" e "pensao" coincidem na pesquisa de texto (spec 006).
create extension if not exists unaccent with schema extensions;
