from flask import Flask
from markupsafe import escape

app = Flask(__name__)


@app.route('/')
def Hello_World():
    return f"Hello {escape(name)}"

if __name__ == '__main__':
    name = '<script>alert("HELLO!")</script>'
    app.run('0.0.0.0', 8888)