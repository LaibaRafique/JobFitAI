from flask import Flask
import os

app = Flask(
    __name__,
    template_folder='templates',
    static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
)

from app import routes
