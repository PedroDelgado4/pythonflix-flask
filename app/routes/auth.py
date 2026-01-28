from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import User
from .. import db

# Creamos el blueprint
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Página de login
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash('Has iniciado sesión correctamente', 'success')
            return redirect(url_for('catalog.get_home'))
        else:
            flash('Usuario o contraseña incorrectos', 'danger')

    return render_template('login.html')


# Página de registro
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form.get('email', f"{username}@example.com")  # opcional si no tienes campo email

        if User.query.filter_by(username=username).first():
            flash('El usuario ya existe', 'warning')
            return redirect(url_for('auth.register'))

        # Aquí usamos el setter de password
        new_user = User(username=username, email=email)
        new_user.password = password  # ✅ se guarda encriptado automáticamente

        db.session.add(new_user)
        db.session.commit()

        flash('Usuario registrado con éxito. Inicia sesión ahora.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')


# Cerrar sesión
@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión correctamente', 'info')
    return redirect(url_for('catalog.get_home'))