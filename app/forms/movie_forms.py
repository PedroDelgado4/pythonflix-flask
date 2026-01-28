from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, SelectField, FileField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, NumberRange
from app.models import Category

class MovieForm(FlaskForm):
    title = StringField("Título", validators=[DataRequired(), Length(max=100)])
    synopsis = TextAreaField("Sinopsis", validators=[Optional(), Length(max=500)])
    duration = IntegerField("Duración (min)", validators=[Optional(), NumberRange(min=1, max=600)])
    category_id = SelectField("Categoría", coerce=int, validators=[Optional()])
    poster_path = FileField("Póster", validators=[Optional()])
    submit = SubmitField("Guardar")

    def set_category_choices(self):
        self.category_id.choices = [(0, "Sin categoría")] + [
            (c.id, c.name) for c in Category.query.order_by(Category.name).all()
        ]
