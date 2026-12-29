from app import app, mysql
from flask import render_template, request, redirect, session
from werkzeug.security import check_password_hash


@app.before_request
def proteger_rutas():
    # Solo el login y los archivos estáticos son públicos
    if request.endpoint not in ('login', 'static') and 'admin' not in session:
        return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        usuario = request.form['usuario'].strip()
        clave = request.form['clave']
        cursor = mysql.connection.cursor()
        cursor.execute('SELECT * FROM administradores WHERE usuario=%s', (usuario,))
        admin = cursor.fetchone()
        cursor.close()
        if admin and check_password_hash(admin['clave'], clave):
            session['admin'] = admin['usuario']
            return redirect('/')
        error = 'Usuario o contraseña incorrectos.'
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')
