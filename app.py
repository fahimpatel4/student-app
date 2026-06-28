from flask import Flask
import psycopg2

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host="172.17.0.1",
        database="studentdb",
        user="postgres",
        password="admin123"
    )

@app.route("/")
def home():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students ORDER BY marks DESC")
    students = cur.fetchall()
    cur.close()
    conn.close()

    rows = ""
    for s in students:
        rows += f"<tr><td>{s[0]}</td><td>{s[1]}</td><td>{s[2]}</td><td>{s[3]}</td></tr>"

    return f"""<!DOCTYPE html>
<html>
<head>
<title>Student DB</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Arial,sans-serif;background:#1a1a2e;display:flex;justify-content:center;align-items:center;min-height:100vh}}
.container{{background:white;border-radius:15px;padding:30px;width:600px}}
h1{{color:#1a1a2e;text-align:center;margin-bottom:20px}}
table{{width:100%;border-collapse:collapse}}
th{{background:#e94560;color:white;padding:10px}}
td{{padding:10px;text-align:center;border-bottom:1px solid #eee}}
tr:hover{{background:#f5f5f5}}
</style>
</head>
<body>
<div class="container">
<h1>Student Records</h1>
<table>
<tr><th>ID</th><th>Name</th><th>Marks</th><th>Grade</th></tr>
{rows}
</table>
</div>
</body>
</html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
