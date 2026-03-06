USE spotper;
GO

CREATE NONCLUSTERED INDEX IX_faixa_id_album
ON faixa (id_album)
WITH (FILLFACTOR = 100)
ON spot_fg02; 
GO

CREATE NONCLUSTERED INDEX IX_faixa_id_tipo_composicao
ON faixa (id_tipo_composicao)
WITH (FILLFACTOR = 100)
ON spot_fg02;
GO