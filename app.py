from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tareas = []
proximo_id = 1


def agregar_tarea(texto: str) -> dict:
    global proximo_id
    nueva_tarea = {
        "id": proximo_id,
        "texto": texto,
        "completada": False,
    }
    tareas.append(nueva_tarea)
    proximo_id += 1
    return nueva_tarea


def completar_tarea(id_tarea: int) -> bool:
    for tarea in tareas:
        if tarea["id"] == id_tarea:
            tarea["completada"] = True
            return True
    return False


@app.route("/")
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t['completada'])
    return render_template("index.html", tareas=tareas_ordenadas)


@app.route('/agregar', methods=['POST'])
def agregar():
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect(url_for("index"))


@app.route('/completar/<int:id>', methods=['POST'])
def completar(id):
    completar_tarea(id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)