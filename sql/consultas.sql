
/* a) Listar os álbuns com preço de compra maior que a média de preços de
compra de todos os álbuns */


SELECT id_album, descricao, preco_compra
FROM album
WHERE preco_compra > (SELECT AVG(preco_compra) FROM album);




/* b) Listar nome da gravadora com maior número de playlists que possuem
pelo uma faixa composta pelo compositor Dvorack */


SELECT TOP 1
           g.nome AS Nome_Gravadora,
           COUNT(DISTINCT fp.id_playlist) AS Qtd_Playlists
       FROM gravadora g
       JOIN album a ON g.cod_gravadora = a.cod_gravadora
       JOIN faixa_compositor fc ON a.id_album = fc.id_album
       JOIN compositor c ON fc.id_compositor = c.id_compositor
       JOIN faixa_playlist fp ON fc.id_album = fp.id_album AND fc.num_faixa = fp.num_faixa
       WHERE c.nome LIKE '%Dvorack%'
       GROUP BY g.nome
       ORDER BY Qtd_Playlists DESC



/* c) Listar nome do compositor com maior número de faixas nas playlists
existentes */


SELECT TOP 1
   c.nome,
   COUNT(*) AS total_faixas
FROM compositor c, faixa_compositor cf, faixa_playlist fp
WHERE
   c.id_compositor = cf.id_compositor AND
   cf.num_faixa = fp.num_faixa AND
   cf.id_album = fp.id_album
GROUP BY c.id_compositor, c.nome
ORDER BY total_faixas DESC;





/* d) Listar playlists, cujas faixas (todas) têm tipo de composição “Concerto” e
período “Barroco”. */


SELECT P.nome
FROM playlist P
WHERE EXISTS (SELECT 1 FROM faixa_playlist WHERE id_playlist = P.id_playlist) 
AND NOT EXISTS (
   SELECT 1
   FROM faixa_playlist FP
   JOIN faixa F
       ON FP.id_album = F.id_album AND FP.num_faixa = F.num_faixa
   JOIN tipo_composicao TC
       ON F.id_tipo_composicao = TC.id_tipo_composicao
   JOIN faixa_compositor FC_Link
       ON F.id_album = FC_Link.id_album AND F.num_faixa = FC_Link.num_faixa
   JOIN compositor C
       ON FC_Link.id_compositor = C.id_compositor
   JOIN periodo_musical PM
       ON C.id_periodo = PM.id_periodo
   WHERE FP.id_playlist = P.id_playlist
     AND (TC.descricao <> 'Concerto' OR PM.descricao <> 'Barroco')
);



