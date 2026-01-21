import sqlite3

DB_PATH = "/data/traffic.db"

def generate_report():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("\n===== Estatísticas de Tráfego =====")

    total = cursor.execute("SELECT COUNT(*) FROM packets").fetchone()[0]
    print(f"Total de pacotes capturados: {total}")

    proto_stats = cursor.execute(
        "SELECT protocol, COUNT(*) FROM packets GROUP BY protocol"
    ).fetchall()
    print("Pacotes por protocolo:", dict(proto_stats))

    top_src = cursor.execute(
        "SELECT src_ip, COUNT(*) FROM packets GROUP BY src_ip ORDER BY COUNT(*) DESC LIMIT 5"
    ).fetchall()
    print("Top 5 IPs de origem:", top_src)

    top_dst = cursor.execute(
        "SELECT dst_ip, COUNT(*) FROM packets GROUP BY dst_ip ORDER BY COUNT(*) DESC LIMIT 5"
    ).fetchall()
    print("Top 5 IPs de destino:", top_dst)

    conn.close()

if __name__ == "__main__":
    generate_report()
