from tkinter.filedialog import askopenfile

from flask import Flask,jsonify, request
from dateutil.relativedelta import relativedelta
from datetime import datetime

app = Flask(__name__)


@app.route('/')
def home():
    return '<h1>Hello World!</h1>'



@app.route('/data/<data_entrada>')
def data_entrada_(data_entrada):

    data_entrada_convertida = datetime.strptime(data_entrada, '%Y-%m-%d').date()

    data_atual = datetime.today().date()

    diff = relativedelta(data_atual, data_entrada_convertida)
    try:
        if data_entrada_convertida < data_atual:
            situacao = "Passado"
        elif data_entrada_convertida > data_atual:
            situacao = "Futuro"
        else:
            situacao = "Presente"

        return jsonify({
            "situacao": situacao,
            "dias_diferenca": abs((data_atual - data_entrada_convertida).days),
            "meses_diferenca": abs((diff.years * 12 + diff.months)),
            "anos_diferenca": abs(diff.years)
        })

    except (ValueError, TypeError):
        return jsonify({"erro": "Formato de data inválido"})


if __name__ == '__main__':
    app.run(debug=True, port=5003)





# from flask import Flask
# import datetime
# from datetime import datetime
# #datetime biblioteca de tempo / data
# import datetime
#
# app = Flask(__name__)
#
# @app.route("/")
# def home():
#     return "<h1>Hello World!</h1>"
#
#
# @app.route("/maior_menor/<n1>/<n2>")
#     #atividade 3
# #@app.route("/data/<data_entrada>")
# def maior_menor(n1, n2):
#     #logica if
#     n1 = int(n1)
#     n2 = int(n2)
#     if n1 > n2:
#         return f'N1 {n1} é maior que N2 {n2}'
#         """dados =
#             {
#             'nome_n1': n1,
#             'n2': n2
#         }
#         #return jsonfy()"""
#     else:
#         return f'N2 {n2} é maior que N1 {n1}'
#
#
#
# @app.route("/verificar-data/<data_entrada>")
# def verificar_data(data_entrada):
#     data_convertida = datetime.datetime.strptime(data_entrada, '%d/%m/%Y')
#     agora_now = datetime.datetime.now()
#     agora_today = datetime.datetime.today()
#     if data_convertida.date() > agora_today.date():
#         var_situacao = f'Futuro {data_convertida.date()}'
#     elif data_convertida.date() < agora_now.date():
#         var_situacao = f'Passado {data_convertida.date()}'
#     else:
#         var_situacao = f'Presente {data_convertida.date()}'
#     print(f'today:{agora_today} x now:{agora_now} ')
#     print(f'data_tipo:{data_convertida.date()}')
#     print(f'data_tipo_:{data_convertida.date == agora_today.date()}')
#
#
#     return f'{var_situacao}, falta quantos dias, mes e ano'
#
# # @app.route('/data')
# def data():
# # alimentar variavel com o tempo "agora"
# tempo = datetime.datetime.now
#
#
# # exemplos aplicacao
# print(f'"datetime. now()": {tempo}')
#
#
# # tratar datas
# print(f'Ano "tempo. year" : {tempo.year}-Mes : {tempo.month}-Dia: {tempo.day})')
#
#
# # tempo.strftime para configurar modo de exibição
# print(tempo.strftime('%A %d, %B %Y %I : %M %p '))
#
#
# # tratar horas
# print(
#     f'Hora "tempo. hour": {tempo.hour} | Minuto "tempo. minute": {tempo.minute} | Segundo "tempo. second" : {tempo.second}')
#
#
#


