from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import math

app = Flask(__name__)
DB_PATH = "valorant.db"

ENDPOINTS = ["agents", "maps", "teams", "players", "matches", "series", "tournaments"]

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return redirect(url_for("view_endpoint", category="agents"))

@app.route("/<category>")
def view_endpoint(category):
    if category not in ENDPOINTS:
        return "Endpoint non trouvé", 404

    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('q', '')
    per_page = 20

    conn = get_db_connection()
    cursor = conn.cursor()

    # Déterminer la colonne de recherche (nom ou display_name)
    columns_info = cursor.execute(f"PRAGMA table_info({category})").fetchall()
    cols = [info['name'] for info in columns_info]
    
    search_col = None
    if 'name' in cols:
        search_col = 'name'
    elif 'display_name' in cols:
        search_col = 'display_name'
    elif 'acronym' in cols:
        search_col = 'acronym'

    where_clause = ""
    params = []
    if search_query and search_col:
        where_clause = f"WHERE {search_col} LIKE ?"
        params.append(f"%{search_query}%")

    # Compter le total pour la pagination
    total_count = cursor.execute(f"SELECT COUNT(*) FROM {category} {where_clause}", params).fetchone()[0]
    total_pages = math.ceil(total_count / per_page)

    # Récupérer les données
    offset = (page - 1) * per_page
    query = f"SELECT * FROM {category} {where_clause} LIMIT ? OFFSET ?"
    data = cursor.execute(query, params + [per_page, offset]).fetchall()
    
    conn.close()

    return render_template(
        "list.html",
        endpoints=ENDPOINTS,
        active_endpoint=category,
        data=data,
        columns=cols,
        page=page,
        total_pages=total_pages,
        search_query=search_query
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)
