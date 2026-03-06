import pyodbc


dados_conexao = (
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=localhost,1433;" 
    "Database=spotper;"
    "UID=sa;"  
    "PWD=SenhaForte123!;" 
    "TrustServerCertificate=yes;"
)

try:
    cnxn = pyodbc.connect(dados_conexao)    
    cursor = cnxn.cursor()
    print("Conexão bem sucedida!")
    
    # teste 
    cursor.execute("SELECT * FROM gravadora")
    for linha in cursor.fetchall():
        print(linha)

except Exception as e:
    print(f"Erro ao conectar: {e}")