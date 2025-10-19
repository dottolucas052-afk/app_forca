from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "segredo"

PALAVRAS = ["banana", "computador", "python", "teclado", "internet", "Vasco da Gama"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/novo_jogo")
def novo_jogo():
    palavra = random.choice(PALAVRAS)
    session["palavra"] = palavra
    session["display"] = ["_"] * len(palavra)
    session["erros"] = 0
    session["tentadas"] = []
    return redirect(url_for("jogo"))

@app.route("/jogo", methods=["GET", "POST"])
def jogo():
    if "palavra" not in session:
        return redirect(url_for("novo_jogo"))

    palavra = session["palavra"]
    display = session["display"]
    erros = session["erros"]
    tentadas = session["tentadas"]

    mensagem = ""

    if request.method == "POST":
        tentativa = request.form.get("tentativa", "").lower()

        if len(tentativa) == 1:  # chute de letra
            if tentativa in tentadas:
                mensagem = f"Você já tentou a letra '{tentativa}'."
            elif tentativa in palavra:
                for i, letra in enumerate(palavra):
                    if letra == tentativa:
                        display[i] = letra
                mensagem = f"Boa! A letra '{tentativa}' está na palavra."
            else:
                erros += 1
                mensagem = f"A letra '{tentativa}' não está na palavra."
            tentadas.append(tentativa)

        elif len(tentativa) > 1:  # chute de palavra
            if tentativa == palavra:
                display = list(palavra)
                mensagem = "Parabéns! Você acertou a palavra!"
            else:
                erros += 1
                mensagem = f"A palavra '{tentativa}' não está correta."

        session["display"] = display
        session["erros"] = erros
        session["tentadas"] = tentadas

    vitoria = "_" not in display
    derrota = erros >= 6

    return render_template("jogo.html",
                           display=" ".join(display),
                           erros=erros,
                           tentadas=tentadas,
                           mensagem=mensagem,
                           vitoria=vitoria,
                           derrota=derrota,
                           palavra=palavra)

if __name__ == "__main__":
    app.run(debug=True)
