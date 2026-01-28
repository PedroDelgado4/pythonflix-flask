# app/forms/user_forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional

class UserForm(FlaskForm):
    username = StringField("Nombre de usuario", validators=[DataRequired(), Length(max=80)])
    email = StringField("Correo electrónico", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Contraseña (solo para nuevos usuarios)", validators=[Optional(), Length(min=4)])
    role = SelectField("Rol", choices=[("admin", "Administrador"), ("client", "Cliente")], validators=[DataRequired()])
    submit = SubmitField("Guardar")
