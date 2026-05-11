from flask import Flask


app = Flask(__name__) # inicio o flask

@app.route('/') # Isso é o decorator, ele é usado para mapear a função abaixo para a rota '/'
def decorator():
    return 'O decorator é ???' # Isso é o que será retornado quando a rota '/' for acessada

@app.route('/decorator') # Isso é outro decorator, mapeando a função abaixo para a rota '/hello'
def hello():
    return 'Um decorator (ou decorador) é um padrão de projeto estrutural que permite adicionar novos comportamentos ou funcionalidades a objetos, funções ou métodos existentes de forma dinâmica, sem alterar seu código-fonte original. Eles "embrulham" (wrap) a funcionalidade original, agindo como um invólucro para executar códigos antes ou depois da execução principal' # Isso é o que será retornado quando a rota '/hello' for acessada

if __name__ == '__main__':
    app.run(debug=True) # Isso inicia o servidor Flask em modo de depuração, o que é útil para desenvolvimento
