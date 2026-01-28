from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, SelectField, FileField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, NumberRange
from app.models import Category

class SeriesForm(FlaskForm):
    title = StringField("Título", validators=[DataRequired(), Length(max=100)])
    synopsis = TextAreaField("Sinopsis", validators=[Optional(), Length(max=500)])
    episode_duration = IntegerField("Duración por episodio (min)", validators=[Optional(), NumberRange(min=1, max=600)])
    num_episodes = IntegerField("Número de episodios", validators=[Optional(), NumberRange(min=1)])
    num_seasons = IntegerField("Número de temporadas", validators=[Optional(), NumberRange(min=1)])
    category_id = SelectField("Categoría", coerce=int, validators=[Optional()])
    poster_path = FileField("Póster", validators=[Optional()])
    submit = SubmitField("Guardar")

    def set_category_choices(self):
        self.category_id.choices = [(0, "Sin categoría")] + [
            (c.id, c.name) for c in Category.query.order_by(Category.name).all()
        ]
