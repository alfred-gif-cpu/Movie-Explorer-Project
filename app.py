from flask import Flask, render_template, request, redirect, url_for
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

# Homepage 
@app.route("/", methods=["GET", "POST"])
def index():
    query = ""
    movies = []
    
    if request.method == "POST":
        query = request.form.get("query")
        url = f"{BASE_URL}/search/movie?api_key={API_KEY}&query={query}"
        response = requests.get(url).json()
        movies = response.get("results", [])
    else:
        # Trending movies
        url = f"{BASE_URL}/trending/movie/week?api_key={API_KEY}"
        response = requests.get(url).json()
        movies = response.get("results", [])
    
    return render_template("index.html", movies=movies, query=query)

# Movie details 
@app.route("/movie/<int:movie_id>")
def movie_detail(movie_id):
    url = f"{BASE_URL}/movie/{movie_id}?api_key={API_KEY}&append_to_response=videos,recommendations"
    response = requests.get(url).json()
    
    movie = response
    videos = movie.get("videos", {}).get("results", [])
    trailers = [v for v in videos if v["type"] == "Trailer" and v["site"] == "YouTube"]
    
    recommendations = movie.get("recommendations", {}).get("results", [])
    
    return render_template("movie_detail.html", movie=movie, trailers=trailers, recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)

    
