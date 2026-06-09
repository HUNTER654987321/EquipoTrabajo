from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash

from blueprintapp.app import db
from blueprintapp.miembros.models import Miembro

bp_auth = Blueprint('auth', __name__, template_folder='templates')

@bp_auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        usuario = Miembro.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.password, password):
            login_user(usuario)
            return redirect(url_for('core.inicio'))

        flash('Correo o contrasena incorrectos')

    return render_template('auth/login.html')


@bp_auth.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        password = request.form.get('password')

        existe = Miembro.query.filter_by(email=email).first()

        if existe:
            flash('Ese correo ya esta registrado')
            return redirect(url_for('auth.registro'))

        nuevo_usuario = Miembro(
            nombre=nombre,
            email=email,
            password=generate_password_hash(password)
        )

        db.session.add(nuevo_usuario)
        db.session.commit()

        flash('Cuenta creada correctamente')
        return redirect(url_for('auth.login'))

    return render_template('auth/registro.html')


@bp_auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))