
from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson import ObjectId


app = Flask(
    __name__,
    static_folder="static",
    static_url_path="/static"
)

app.secret_key = "cine-estrella-2026"


# Conexion a MongoDB
cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["cine_db"]

peliculas = db["peliculas"]
reservaciones = db["reservaciones"]
resenas = db["resenas"]


@app.route("/")
def inicio():
    lista = list(peliculas.find())
    return render_template("index.html", peliculas=lista)


@app.route("/reservar/<nombre>", methods=["GET", "POST"])
def reservar(nombre):

    pelicula = peliculas.find_one({"nombre": nombre})

    if pelicula is None:
        flash("La pelicula no existe")
        return redirect(url_for("inicio"))

    if request.method == "POST":

        cliente_nombre = request.form["nombre"]
        horario = request.form["horario"]
        asiento = request.form["asiento"]

        # Revisar si el asiento ya esta ocupado
        ocupado = reservaciones.find_one({
            "pelicula": nombre,
            "horario": horario,
            "asiento": asiento
        })

        if ocupado:
            flash("Este asiento ya esta ocupado")
            return redirect(url_for("reservar", nombre=nombre))

        # Guardar reservacion
        nueva_reserva = {
            "cliente": cliente_nombre,
            "pelicula": nombre,
            "horario": horario,
            "asiento": asiento
        }

        reservaciones.insert_one(nueva_reserva)

        flash("Reservacion realizada correctamente")
        return redirect(url_for("inicio"))

    horarios = pelicula["horarios"]

    asientos_ocupados = list(reservaciones.find(
        {"pelicula": nombre},
        {"asiento": 1, "horario": 1, "_id": 0}
    ))

    return render_template(
        "reservar.html",
        pelicula=pelicula,
        horarios=horarios,
        asientos_ocupados=asientos_ocupados
    )


@app.route("/resenas", methods=["GET", "POST"])
def resenas_pagina():

    lista_peliculas = list(peliculas.find())

    if request.method == "POST":

        nombre = request.form["nombre"]
        pelicula = request.form["pelicula"]
        comentario = request.form["comentario"]
        calificacion = request.form["calificacion"]

        nueva_resena = {
            "nombre": nombre,
            "pelicula": pelicula,
            "comentario": comentario,
            "calificacion": int(calificacion)
        }

        resenas.insert_one(nueva_resena)

        flash("Tu resena se guardo correctamente")
        return redirect(url_for("resenas_pagina"))

    lista_resenas = list(resenas.find())

    return render_template(
        "resenas.html",
        peliculas=lista_peliculas,
        resenas=lista_resenas
    )


@app.route("/confirmacion/<id_reservar>")
def confirmacion(id_reservar):

    try:
        reservar_doc = reservaciones.find_one({"_id": ObjectId(id_reservar)})
    except Exception:
        reservar_doc = None

    if reservar_doc is None:
        flash("La reserva no existe")
        return redirect(url_for("inicio"))

    pelicula = peliculas.find_one({"nombre": reservar_doc["pelicula"]})

    reservar = {
        "cliente": reservar_doc["cliente"],
        "pelicula": reservar_doc["pelicula"],
        "horario": reservar_doc["horario"],
        "asiento": reservar_doc["asiento"],
        "calificacion": pelicula["calificacion"] if pelicula else "-",
        "duracion": pelicula["duracion"] if pelicula else "-",
        "folio": str(reservar_doc["_id"])[-6:].upper()
    }

    return render_template("confirmacion.html", reservar=reservar)

if __name__ == "__main__":
    app.run(debug=True)
