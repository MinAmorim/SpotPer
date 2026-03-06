USE spotper;
GO

CREATE FUNCTION FN_Albuns_Por_Compositor
(
    @nome_compositor VARCHAR(100) 
)
RETURNS TABLE
AS
RETURN
(
    SELECT DISTINCT
        a.id_album,          
        a.descricao,
        a.data_compra,
        a.data_gravacao,     
        a.meio_fisico,
        a.preco_compra
    FROM album a
    JOIN faixa_compositor fc
        ON a.id_album = fc.id_album
    JOIN compositor c
        ON fc.id_compositor = c.id_compositor
    WHERE c.nome LIKE '%' + @nome_compositor + '%'
);
GO