from flask import Flask, request, Response, render_template
import numpy as np
import cv2 as cv

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home_page():
        return render_template("index.html")

    @app.route("/request", methods=["POST"])
    def handle_request():
        if request.method == "POST" :
            return Response(request.data, "image/webp")

    return app
