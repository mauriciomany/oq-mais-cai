CREATE TABLE IF NOT EXISTS instituicao (
    id_instituicao SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    sigla VARCHAR(30),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS processo_seletivo (
    id_processo_seletivo SERIAL PRIMARY KEY,
    id_instituicao INTEGER REFERENCES instituicao(id_instituicao),
    nome VARCHAR(150) NOT NULL,
    ano INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS prova (
    id_prova SERIAL PRIMARY KEY,
    id_processo_seletivo INTEGER REFERENCES processo_seletivo(id_processo_seletivo),
    nome VARCHAR(200) NOT NULL,
    tipo_prova VARCHAR(80),
    dia VARCHAR(30),
    caderno VARCHAR(50),
    arquivo_local TEXT,
    url_fonte TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS area_conhecimento (
    id_area_conhecimento SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS disciplina (
    id_disciplina SERIAL PRIMARY KEY,
    id_area_conhecimento INTEGER REFERENCES area_conhecimento(id_area_conhecimento),
    nome VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS questao (
    id_questao SERIAL PRIMARY KEY,
    id_prova INTEGER REFERENCES prova(id_prova),
    numero INTEGER NOT NULL,
    enunciado TEXT,
    gabarito VARCHAR(10),
    possui_texto BOOLEAN DEFAULT FALSE,
    possui_imagem BOOLEAN DEFAULT FALSE,
    possui_grafico BOOLEAN DEFAULT FALSE,
    possui_tabela BOOLEAN DEFAULT FALSE,
    possui_formula BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alternativa (
    id_alternativa SERIAL PRIMARY KEY,
    id_questao INTEGER REFERENCES questao(id_questao),
    letra VARCHAR(5) NOT NULL,
    texto TEXT
);

CREATE TABLE IF NOT EXISTS tema (
    id_tema SERIAL PRIMARY KEY,
    id_disciplina INTEGER REFERENCES disciplina(id_disciplina),
    nome VARCHAR(200) NOT NULL
);

CREATE TABLE IF NOT EXISTS subtema (
    id_subtema SERIAL PRIMARY KEY,
    id_tema INTEGER REFERENCES tema(id_tema),
    nome VARCHAR(200) NOT NULL
);

CREATE TABLE IF NOT EXISTS questao_classificacao (
    id_questao_classificacao SERIAL PRIMARY KEY,
    id_questao INTEGER REFERENCES questao(id_questao),
    id_disciplina INTEGER REFERENCES disciplina(id_disciplina),
    id_tema INTEGER REFERENCES tema(id_tema),
    id_subtema INTEGER REFERENCES subtema(id_subtema),
    tipo_cobranca VARCHAR(80),
    dificuldade_estimada VARCHAR(30),
    peso NUMERIC(5,2) DEFAULT 1.00,
    status_revisao VARCHAR(30) DEFAULT 'preliminar',
    justificativa TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS redacao_tema (
    id_redacao_tema SERIAL PRIMARY KEY,
    id_prova INTEGER REFERENCES prova(id_prova),
    tema_oficial TEXT NOT NULL,
    eixo_tematico VARCHAR(150),
    problema_social TEXT,
    temas_correlatos TEXT,
    repertorios_possiveis TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
