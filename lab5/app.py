"""Вебзастосунок lab5: читає student_record з MySQL або PostgreSQL."""
import fcntl
import html
import os
import socket
import struct

from flask import Flask

STUDENT_NAME = "Луценко Андрій"
STUDENT_GROUP = "6.F2.25-пі-с2"

DB_DRIVER = os.getenv("DB_DRIVER", "mysql")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "lab5")
DB_USER = os.getenv("DB_USER", "lab5")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
TIMEOUT = 3  # секунд; загальна відповідь з помилкою < 5 с

app = Flask(__name__)


def ipv4_addresses():
    """IPv4-адреси всіх інтерфейсів контейнера."""
    result = []
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        for _, name in socket.if_nameindex():
            try:
                packed = fcntl.ioctl(s.fileno(), 0x8915, struct.pack("256s", name.encode()[:15]))
                result.append(f"{name}: {socket.inet_ntoa(packed[20:24])}")
            except OSError:
                pass
    finally:
        s.close()
    return result


def read_records():
    if DB_DRIVER == "mysql":
        import pymysql
        conn = pymysql.connect(
            host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASSWORD,
            database=DB_NAME, charset="utf8mb4",
            connect_timeout=TIMEOUT, read_timeout=TIMEOUT, write_timeout=TIMEOUT,
        )
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT id, full_name, group_code FROM student_record")
                return cur.fetchall()
        finally:
            conn.close()
    import psycopg2
    conn = psycopg2.connect(
        host=DB_HOST, port=DB_PORT, user=DB_USER, password=DB_PASSWORD,
        dbname=DB_NAME, connect_timeout=TIMEOUT,
        options=f"-c statement_timeout={TIMEOUT * 1000}",
    )
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, full_name, group_code FROM student_record")
            return cur.fetchall()
    finally:
        conn.close()


@app.route("/")
def index():
    try:
        rows = read_records()
        data = "<table border='1' cellpadding='6'><tr><th>id</th><th>full_name</th><th>group_code</th></tr>"
        data += "".join(
            "<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in rows
        )
        data += "</table>"
    except Exception as exc:  # noqa: BLE001
        data = f"<p style='color:#b00020'><b>Помилка підключення до БД:</b> {html.escape(type(exc).__name__)}: {html.escape(str(exc))}</p>"
    body = f"""<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> {STUDENT_NAME}, група {STUDENT_GROUP}</p>
<p><b>Hostname:</b> {html.escape(socket.gethostname())}</p>
<p><b>IPv4:</b> {html.escape(', '.join(ipv4_addresses()))}</p>
<p><b>СКБД:</b> {html.escape(DB_DRIVER)}</p>
<p><b>Підключення:</b> {html.escape(DB_HOST)}:{DB_PORT}</p>
<h2>student_record</h2>
{data}
</body></html>"""
    return body


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, threaded=True)
