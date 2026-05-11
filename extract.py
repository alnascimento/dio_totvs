import pandas as pd

df = pd.read_excel("E:\\Cursos\\DIO\\Desafio\\Desafio.xlsx")
user_ids = df["UserID"].tolist()
print(user_ids)
