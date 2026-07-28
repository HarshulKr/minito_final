import os

from dotenv import load_dotenv
from flask import Flask
from flask_cors import CORS

load_dotenv()

from db import close_db
from routes.auth import auth
from routes.customer import customer
from routes.order import order
from routes.admin import admin
from routes.manager import manager
from routes.delivery import delivery


app = Flask(__name__)
app.teardown_appcontext(close_db)

# Locally (no CORS_ORIGINS set) allow everything, which is what development needs.
# In production the host sets CORS_ORIGINS to the deployed frontend URL so the API
# isn't callable from arbitrary sites.
_origins = os.environ.get("CORS_ORIGINS")
CORS(app, origins=[o.strip() for o in _origins.split(",")] if _origins else "*")

app.register_blueprint(auth, url_prefix="/auth")
app.register_blueprint(customer, url_prefix="/customer")
app.register_blueprint(order, url_prefix="/order")
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(manager, url_prefix="/manager")
app.register_blueprint(delivery, url_prefix="/delivery")

@app.route("/")
def home():
    return {"message": "Minito backend running"}

@app.route("/health")
def health():
    # Hosts poll this to decide if the service is up, so it checks the DB too --
    # a process that can't reach MySQL is not actually healthy.
    from db import get_db
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        cursor.close()
        # No db.close() here -- teardown_appcontext releases the connection.
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "degraded", "database": str(e)}, 503

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
