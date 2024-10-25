WITH nome_decada AS (
    SELECT 
        nome,
        FLOOR(ano / 10) * 10 AS decada,
        SUM(total) AS total_usos
    FROM 
        meubanco.tabela_exemplo
    WHERE 
        ano >= 1950
    GROUP BY 
        nome, 
        FLOOR(ano / 10) * 10
),
ranking_nomes AS (
    SELECT 
        nome,
        decada,
        total_usos,
        ROW_NUMBER() OVER (PARTITION BY decada ORDER BY total_usos DESC) AS rank
    FROM 
        nome_decada
)
SELECT 
    nome, 
    decada, 
    total_usos
FROM 
    ranking_nomes
WHERE 
    rank <= 3
ORDER BY 
    decada ASC, 
    rank ASC;