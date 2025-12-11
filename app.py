from flask import Flask, Blueprint, render_template
from router.router import register_routes
import click
from db.init_db import init_database


app = Flask(__name__)


register_routes(app)


@app.route("/")
def home():
    return render_template("home.html")


# ============================
#   CLI команда: flask init-db
# ============================

@app.cli.command("init-db")
def init_db_command():
    """
    Ініціалізує базу даних.
    Викликається командою:
        flask init-db
    """
    click.echo("Ініціалізація бази даних...")
    init_database()
    click.echo("Готово! База даних ініціалізована.")


if __name__ == "__main__":
    app.run(debug=True)
