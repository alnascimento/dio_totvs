import pandas as pd

# Carregar o Excel
df = pd.read_excel("E:\\Cursos\\DIO\\Desafio\\Desafio.xlsx")

# Criar/atualizar a coluna Mensage2 com texto personalizado
df["MENSAGE2"] = "Bem-vindo ao desafio de ETL!"

# Se quiser personalizar por usuário, pode usar o UserID:
df["MENSAGE2"] = df["NAME"].apply(
    lambda nome: f"Olá usuário {nome}, seja bem-vindo ao desafio de ETL!"
)

# Salvar de volta no Excel
df.to_excel("E:\\Cursos\\DIO\\Desafio\\Desafio_transformado.xlsx", index=False)
