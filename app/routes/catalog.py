from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app.models import db, Movie, Series, UserMovie, UserSeries, Category

catalog_bp = Blueprint('catalog', __name__)

@catalog_bp.route('/')
def get_home():
    return render_template('home.html')

@catalog_bp.route('/movies')
def get_movies():
    movies = Movie.query.order_by(Movie.title).all()
    return render_template('movies.html', movies=movies)

@catalog_bp.route('/series')
def get_series():
    series = Series.query.order_by(Series.title).all()
    return render_template('series.html', series=series)

@catalog_bp.route('/movies/<int:movie_id>')
def movie_detail(movie_id):
    """
    Muestra el detalle de una película y el estado del usuario respecto a ella
    (vista / favorita).
    """
    movie = Movie.query.get_or_404(movie_id)

    from flask_login import current_user
    user_id = current_user.id if current_user.is_authenticated else 1

    relation = UserMovie.query.filter_by(user_id=user_id, movie_id=movie_id).first()

    return render_template("movie_detail.html", movie=movie, relation=relation)

@catalog_bp.route('/series/<int:series_id>')
def series_detail(series_id):

    # Muestra el detalle de una serie y el estado del usuario respecto a ella.

    series = Series.query.get_or_404(series_id)
    from flask_login import current_user
    user_id = current_user.id if current_user.is_authenticated else 1

    relation = UserSeries.query.filter_by(user_id=user_id, series_id=series_id).first()

    return render_template("series_detail.html", series=series, relation=relation)
@catalog_bp.route('/favorites')
@login_required
def get_favorites():
    # Página de contenido favorito (películas + series).

    fav_movies = UserMovie.query.filter_by(user_id=current_user.id, favorite=True).all()
    fav_series = UserSeries.query.filter_by(user_id=current_user.id, favorite=True).all()
    return render_template("favorites.html", fav_movies=fav_movies, fav_series=fav_series)

@catalog_bp.route('/watched')
def get_watched():
    # Página de contenido visto (películas + series).

    watched_movies = UserMovie.query.filter_by(user_id=current_user.id, viewed=True).all()
    watched_series = UserSeries.query.filter_by(user_id=current_user.id, viewed=True).all()
    return render_template("watched.html", watched_movies=watched_movies, watched_series=watched_series)

@catalog_bp.route('/search')
def search():

    # Busca películas y series que contengan el texto introducido por el usuario.

    query = request.args.get("query", "").strip()  # Captura el texto del buscador
    results_movies = []
    results_series = []

    if query:
        # Buscar películas: título, sinopsis o categoría
        results_movies = (
            Movie.query.join(Category)
            .filter(
                (Movie.title.ilike(f"%{query}%"))
                | (Movie.synopsis.ilike(f"%{query}%"))
                | (Category.name.ilike(f"%{query}%"))
            )
            .all()
        )

        # Buscar series: título, sinopsis o categoría
        results_series = (
            Series.query.join(Category)
            .filter(
                (Series.title.ilike(f"%{query}%"))
                | (Series.synopsis.ilike(f"%{query}%"))
                | (Category.name.ilike(f"%{query}%"))
            )
            .all()
        )

    return render_template(
        "search.html",
        query=query,
        results_movies=results_movies,
        results_series=results_series
    )


@catalog_bp.route("/favorite/<string:media_type>/<int:media_id>", methods=["POST"])
@login_required # Protegido por login
def toggle_favorite(media_type, media_id):

    # Cambia el estado de favorito para una película o serie.

    if media_type == "movie":
        record = UserMovie.query.filter_by(user_id=current_user.id, movie_id=media_id).first()
        if not record:
            record = UserMovie(user_id=current_user.id, movie_id=media_id, favorite=True)
            db.session.add(record)
        else:
            record.favorite = not record.favorite
    elif media_type == "series":
        record = UserSeries.query.filter_by(user_id=current_user.id, series_id=media_id).first()
        if not record:
            record = UserSeries(user_id=current_user.id, series_id=media_id, favorite=True)
            db.session.add(record)
        else:
            record.favorite = not record.favorite

    db.session.commit()
    flash("Estado de favorito actualizado.", "success")
    return redirect(request.referrer or url_for("catalog.get_home"))


@catalog_bp.route("/watched/<string:media_type>/<int:media_id>", methods=["POST"])
@login_required
def toggle_watched(media_type, media_id):
    """
    Cambia el estado de 'visto' para una película o serie.
    """
    user_id = current_user.id

    if media_type == "movie":
        record = UserMovie.query.filter_by(user_id=user_id, movie_id=media_id).first()
        if not record:
            record = UserMovie(user_id=user_id, movie_id=media_id, viewed=True)
            db.session.add(record)
        else:
            record.viewed = not record.viewed

    elif media_type == "series":
        record = UserSeries.query.filter_by(user_id=user_id, series_id=media_id).first()
        if not record:
            record = UserSeries(user_id=user_id, series_id=media_id, viewed=True)
            db.session.add(record)
        else:
            record.viewed = not record.viewed

    db.session.commit()
    flash("Estado de visto actualizado", "success")
    return redirect(request.referrer or url_for("catalog.get_home"))