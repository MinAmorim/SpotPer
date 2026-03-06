USE spotper;
GO

CREATE VIEW dbo.VW_Playlist_Quantidade_Albuns
WITH SCHEMABINDING
AS
SELECT 
    p.id_playlist,
    p.nome AS nome_playlist,
    fp.id_album,
    COUNT_BIG(*) AS faixas_do_album 
FROM dbo.playlist p
JOIN dbo.faixa_playlist fp
    ON p.id_playlist = fp.id_playlist
GROUP BY p.id_playlist, p.nome, fp.id_album;
GO

CREATE UNIQUE CLUSTERED INDEX IX_VW_Playlist_Qtde_Albuns
ON dbo.VW_Playlist_Quantidade_Albuns (id_playlist, id_album);
GO



