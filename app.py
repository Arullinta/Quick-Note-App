from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("notes.db")

def create_table():
    con = connect_db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

@app.route("/", methods=["GET", "POST"])
def home():
    con = connect_db()

    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        if title and content:
            con.execute(
                "INSERT INTO notes (title, content) VALUES (?, ?)",
                (title, content)
            )
            con.commit()

    notes = con.execute("SELECT * FROM notes").fetchall()
    con.close()

    return render_template("index.html", notes=notes)

@app.route("/delete/<int:note_id>")
def delete_note(note_id):
    con = connect_db()
    con.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    con.commit()
    con.close()
    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)