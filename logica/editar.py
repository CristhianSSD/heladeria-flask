from app import app
from app import mysql
from flask import render_template, request, redirect
from werkzeug.utils import secure_filename
import os


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    cursor = mysql.connection.cursor()

    if request.method == "POST":
        nombre = request.form["nombre"]
        sabor = request.form["sabor"]
        presentacion = request.form["presentacion"]
        precio = request.form["precio"]
        stock = request.form["stock"]
        disponible = request.form["disponible"]
        imagen = request.files.get("imagen")

        if imagen and imagen.filename:
            # Se subió una imagen nueva
            nombre_imagen = secure_filename(imagen.filename)
            os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
            imagen.save(os.path.join(app.config["UPLOAD_FOLDER"], nombre_imagen))
        else:
            # Se conserva la imagen actual
            cursor.execute("SELECT imagen FROM helados WHERE id=%s", (id,))
            nombre_imagen = cursor.fetchone()["imagen"]

        sql = '''UPDATE helados SET nombre=%s, sabor=%s, presentacion=%s, precio=%s,
                 stock=%s, imagen=%s, disponible=%s WHERE id=%s'''
        cursor.execute(sql, (nombre, sabor, presentacion, precio, stock, nombre_imagen, disponible, id))
        mysql.connection.commit()
        cursor.close()
        return redirect("/")

    cursor.execute("SELECT * FROM helados WHERE id=%s", (id,))
    helado = cursor.fetchone()
    cursor.close()
    return render_template("editar.html", helado=helado)
