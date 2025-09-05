import sqlite3 

hospital = sqlite3.connect('hospital.db')

cursor = hospital.cursor()

# cursor.execute("SELECT nome, cidade FROM pacientes WHERE cidade = 'São Paulo'")
# cursor.execute("SELECT nome, diagnostico FROM pacientes WHERE idade >= '40'")
# cursor.execute("SELECT nome, plano_saude FROM pacientes WHERE plano_saude >= 'Unimed'")
# cursor.execute("SELECT nome, data_internacao FROM pacientes ORDER BY data_internacaO ASC")
# cursor.execute("SELECT nome, diagnostico FROM pacientes WHERE diagnostico >= 'Fratura' ")
cursor.execute("SELECT nome, medico_responsavel FROM pacientes WHERE medico_responsavel = 'Dr. João'")


resultados = cursor.fetchall()

for hospital in resultados:
    print(hospital)