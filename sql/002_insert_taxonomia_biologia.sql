INSERT INTO area_conhecimento (nome)
SELECT 'Ciências da Natureza'
WHERE NOT EXISTS (SELECT 1 FROM area_conhecimento WHERE nome = 'Ciências da Natureza');

INSERT INTO disciplina (id_area_conhecimento, nome)
SELECT id_area_conhecimento, 'Biologia'
FROM area_conhecimento
WHERE nome = 'Ciências da Natureza'
AND NOT EXISTS (SELECT 1 FROM disciplina WHERE nome = 'Biologia');

-- Temas iniciais de Biologia
INSERT INTO tema (id_disciplina, nome)
SELECT d.id_disciplina, t.nome
FROM disciplina d
CROSS JOIN (VALUES
    ('Ecologia'),
    ('Genética'),
    ('Citologia'),
    ('Fisiologia Humana'),
    ('Evolução'),
    ('Botânica'),
    ('Zoologia')
) AS t(nome)
WHERE d.nome = 'Biologia'
AND NOT EXISTS (
    SELECT 1 FROM tema WHERE tema.nome = t.nome AND tema.id_disciplina = d.id_disciplina
);
