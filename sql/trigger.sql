USE spotper;
GO


CREATE TRIGGER trg_ate_64_faixas 
ON faixa
AFTER INSERT, UPDATE
AS 
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (
        SELECT 1
        FROM (
            SELECT id_album, COUNT(*) as total_faixas
            FROM faixa
            WHERE id_album IN (SELECT DISTINCT id_album FROM inserted)
            GROUP BY id_album
        ) t
        WHERE t.total_faixas > 64
    )
    BEGIN
        RAISERROR ('um album não pode conter mais de 64 faixas.', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO

CREATE TRIGGER trg_so_DDD
ON faixa
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (
        SELECT 1
        FROM inserted i
        JOIN faixa_compositor fc
            ON fc.num_faixa = i.num_faixa
           AND fc.id_album  = i.id_album
        JOIN compositor c
            ON c.id_compositor = fc.id_compositor
        JOIN periodo_musical p
            ON p.id_periodo = c.id_periodo
        WHERE p.descricao = 'Barroco'
          AND (i.tipo_gravacao IS NULL OR i.tipo_gravacao <> 'DDD')
    )
    BEGIN
        RAISERROR ('faixas com compositores do periodo barroco só podem ter tipo de gravação DDD.', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO


CREATE TRIGGER trg_meio_fisico_tipo_grav
ON faixa
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (
        SELECT 1
        FROM inserted i
        JOIN album a
            ON a.id_album = i.id_album
        WHERE
            (
                a.meio_fisico = 'CD'
                AND i.tipo_gravacao IS NULL
            )
            OR
            (
                a.meio_fisico IN ('Vinil', 'Download')
                AND i.tipo_gravacao IS NOT NULL
            )
    )
    BEGIN
        RAISERROR ('albuns CD exigem tipo ADD/DDD. Vinil/Download devem ser NULL.', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO
CREATE TRIGGER tgr_valor_compra_album
ON album
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @media_ddd DECIMAL(10,2);
    SELECT @media_ddd = AVG(a.preco_compra)
    FROM dbo.album a
    WHERE a.preco_compra IS NOT NULL
      AND EXISTS (SELECT 1 FROM dbo.faixa f1 WHERE f1.id_album = a.id_album) 
      AND NOT EXISTS (
          SELECT 1
          FROM dbo.faixa f
          WHERE f.id_album = a.id_album
            AND (f.tipo_gravacao IS NULL OR f.tipo_gravacao <> 'DDD')
      );
    
    IF @media_ddd IS NULL
        RETURN;
    
    IF EXISTS (
        SELECT 1
        FROM inserted i
        WHERE i.preco_compra > (3 * @media_ddd)
    )
    BEGIN
        RAISERROR ('o preço de compra não pode ser superior a 3x a média de albuns DDD.', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO