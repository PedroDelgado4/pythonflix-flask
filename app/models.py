# app/models.py
from flask_login import UserMixin, login_manager
from werkzeug.security import generate_password_hash, check_password_hash

from . import db
from sqlalchemy.orm import backref

from . import db

class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)

    # Relación con pelis y series
    movies = db.relationship("Movie", backref = db.backref("category", lazy=True), lazy=True)
    series = db.relationship("Series", backref = db.backref("category", lazy=True), lazy=True)

class Movie(db.Model):
    __tablename__ = 'movies'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    synopsis = db.Column(db.Text)
    duration = db.Column(db.Integer)  # minutos
    poster_path = db.Column(db.String)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    # Relación con USERMOVIE, cascada al borrar pelicula, ya que al borrar una, hay que borrarla de las listas de todos los usuarios tambien
    user_links = db.relationship(
        "UserMovie",
        backref="movie",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class Series(db.Model):
    __tablename__ = 'series'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    synopsis = db.Column(db.Text)
    episode_duration = db.Column(db.Integer)
    num_episodes = db.Column(db.Integer)
    num_seasons = db.Column(db.Integer)
    poster_path = db.Column(db.String)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    #Cascada para borrar series al igual que peliculas
    user_links = db.relationship(
        "UserSeries",
        backref="series",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

class UserMovie(db.Model):
    __tablename__ = 'user_movie'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    movie_id = db.Column(db.Integer, db.ForeignKey('movies.id', ondelete='CASCADE'))
    viewed = db.Column(db.Boolean, default=False)
    favorite = db.Column(db.Boolean, default=False)


class UserSeries(db.Model):
    __tablename__ = 'user_series'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    series_id = db.Column(db.Integer, db.ForeignKey('series.id', ondelete='CASCADE'))
    viewed = db.Column(db.Boolean, default=False)
    favorite = db.Column(db.Boolean, default=False)



class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), default='client', nullable=False)  # admin o client

    # Relaciones con favoritos y vistas
    movies = db.relationship("UserMovie", backref="user", lazy=True)
    series = db.relationship("UserSeries", backref="user", lazy=True)

    # Setter para asignar password como propiedad
    @property
    def password(self):
        raise AttributeError('La contraseña no se puede leer directamente.')

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    # Metodo para verificar contraseña
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.username}>"


    def set_password(self, password):
        # Crea un hash seguro a partir de la contraseña dada.
        # Nunca se guarda la contraseña en texto plano.
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        # Comprueba si la contraseña introducida coincide con la guardada.
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'



