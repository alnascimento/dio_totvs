import pandas as pd

# Extract
df = pd.read_excel("E:\\Cursos\\DIO\\Desafio\\Desafio.xlsx")

# Transform
df["Mensage2"] = df["NAME"].apply(lambda nome: f"Olá {nome}, seja bem-vindo ao desafio de ETL!")

# Load (salvar os dados transformados)
output_path = "E:\\Cursos\\DIO\\Desafio\\Desafio_transformado.xlsx"
df.to_excel(output_path, index=False)

# Confirmar atualização de cada registro
for _, user in df.iterrows():
    success = True  # aqui você pode colocar lógica real de verificação se quiser
    print(f"User {user['NAME']} updated? {success}!")
