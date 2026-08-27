from flask import Flask, render_template, request

app = Flask(__name__)

movies = [
    {
        "id": 1,
        "name": "Avengers Endgame",
        "price": 200
    },
    {
        "id": 2,
        "name": "Interstellar",
        "price": 250
    },
    {
        "id": 3,
        "name": "Jawan",
        "price": 180
    }
]


@app.route("/")
def home():
    return render_template("index.html", movies=movies)


@app.route("/book", methods=["POST"])
def book_movie():
    customer_name = request.form["customer_name"]
    movie_id = int(request.form["movie_id"])
    seats = int(request.form["seats"])

    selected_movie = next(
        movie for movie in movies if movie["id"] == movie_id
    )

    total_amount = selected_movie["price"] * seats

    return render_template(
        "success.html",
        customer_name=customer_name,
        movie_name=selected_movie["name"],
        seats=seats,
        total_amount=total_amount
    )


if __name__ == "__main__":
    app.run(debug=True)
