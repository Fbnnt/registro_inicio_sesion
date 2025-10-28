from flask import render_template, redirect, request, session, flash
from flask_app import app
from flask_app.models.user import User
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def registrar():
    if not User.validate_user(request.form):
        return redirect('/')

    pw = request.form['password']
    pw_hash = bcrypt.generate_password_hash(pw).decode('utf-8')

    datos = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email'],
        "password": pw_hash
    }

    nuevo_id = User.save(datos)
    session['user_id'] = nuevo_id
    return redirect('/success')

@app.route('/login', methods=['POST'])
def entrar():
    user = User.get_by_email(request.form)
    if not user:
        flash("Email o contraseña incorrectos", "login")
        return redirect('/')

    if not bcrypt.check_password_hash(user.password, request.form['password']):
        flash("Email o contraseña incorrectos", "login")
        return redirect('/')

    session['user_id'] = user.id
    return redirect('/success')

@app.route('/success')
def exito():
    if 'user_id' not in session:
        return redirect('/')

    user = User.get_by_id({"id": session['user_id']})
    if not user:
        session.clear()
        return redirect('/')

    return render_template('success.html', user=user)

@app.route('/logout')
def salir():
    session.clear()
    return redirect('/')
