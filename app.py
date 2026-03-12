import csv
from io import StringIO
from flask import make_response

@app.route('/exportar_csv')
@login_required
def exportar_csv():
    conn = sqlite3.connect('leads.db')
    cursor = conn.cursor()
    cursor.execute('SELECT nome, telefone, endereco, tipo_projeto, status FROM leads')
    dados = cursor.fetchall()
    conn.close()

    # Criando o arquivo CSV em memória
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Nome', 'Telefone', 'Endereco', 'Tipo de Projeto', 'Status']) # Cabeçalho
    cw.writerows(dados)
    
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = "attachment; filename=leads_arquitetura.csv"
    output.headers["Content-type"] = "text/csv"
    return output