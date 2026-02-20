"""
Main entry point: Disaster Prediction System dashboard.
Run: python app.py
Registers Flood, Drought, and Earthquake modules as Blueprints at /flood, /drought, /earthquake.
"""
from flask import Flask, render_template
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Register the three modules as blueprints
from flood import flood_bp
from drought import drought_bp
from earth_quake import earthquake_bp

app.register_blueprint(flood_bp, url_prefix="/flood")
app.register_blueprint(drought_bp, url_prefix="/drought")
app.register_blueprint(earthquake_bp, url_prefix="/earthquake")


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/visualizations")
def visualizations():
    """Model insights and visualizations page."""
    return render_template("visualizations.html")


if __name__ == "__main__":
    app.run(debug=True)
