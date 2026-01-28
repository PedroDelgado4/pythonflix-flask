from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length

class CategoryForm(FlaskForm):
    name = StringField("Nombre de la categoría", validators=[DataRequired(), Length(max=50)])
    submit = SubmitField("Guardar")
