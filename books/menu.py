import sqlite3
import json
import os

# memastikan folder output ada
os.makedirs("output", exist_ok=True)


def connect():
    return sqlite3.connect("books.db")


# --- UTILITY UNTUK SIMPAN JSON ---
def save_json(data, filename):
    filepath = f"output/{filename}"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"\n>> File JSON berhasil dibuat: {filepath}\n")


# --- MENU 1: DAFTAR SEMUA BUKU ---
def list_all_books():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT title FROM books")
    rows = cur.fetchall()
    conn.close()

    print("\n=== DAFTAR SEMUA BUKU ===\n")
    for r in rows:
        print(f"- {r[0]}")
    print("\nTotal:", len(rows))

    # Simpan ke JSON -- hanya judul
    data = [{"title": r[0]} for r in rows]
    save_json(data, "daftar_semua_buku.json")



# --- MENU 2: JUMLAH SEMUA BUKU ---
def count_all_books():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM books")
    total = cur.fetchone()[0]
    conn.close()

    print("\nJumlah semua buku:", total)

    save_json({"total_books": total}, "jumlah_semua_buku.json")


# --- MENU 3: DAFTAR BUKU PER KATEGORI ---
def list_by_category():
    conn = connect()
    cur = conn.cursor()

    # Ambil semua kategori unik
    cur.execute("SELECT DISTINCT category FROM books")
    categories = [row[0] for row in cur.fetchall()]

    print("\n=== PILIH KATEGORI ===\n")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    try:
        choice = int(input("\nMasukkan nomor kategori: "))
        category = categories[choice - 1]
    except:
        print("Pilihan tidak valid!")
        return

    # Ambil buku -- hanya ambil TITLE saja
    cur.execute("SELECT title FROM books WHERE category=?", (category,))
    rows = cur.fetchall()
    conn.close()

    print(f"\n=== Buku di kategori {category} ===\n")
    for r in rows:
        print(f"- {r[0]}")
    print("\nTotal:", len(rows))

    # Simpan ke JSON -- hanya judul
    data = [{"title": r[0]} for r in rows]
    save_json(data, f"buku_kategori_{category}.json")

# --- MENU 4: JUMLAH BUKU PER KATEGORI ---
def count_by_category():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT category, COUNT(*) FROM books GROUP BY category")
    rows = cur.fetchall()
    conn.close()

    print("\n=== Jumlah Buku per Kategori ===\n")
    for category, total in rows:
        print(f"{category}: {total}")

    # simpan dalam bentuk dict list
    data = [{"category": category, "total": total} for category, total in rows]
    save_json(data, "jumlah_buku_per_kategori.json")

# --- MENU 5: DAFTAR HARGA SEMUA BUKU ---
def list_all_prices():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT title, price FROM books")
    rows = cur.fetchall()
    conn.close()

    print("\n=== DAFTAR HARGA SEMUA BUKU ===\n")
    for title, price in rows:
        print(f"- {title} | {price}")
    print("\nTotal:", len(rows))

    # simpan ke JSON
    data = [{"title": title, "price": price} for title, price in rows]
    save_json(data, "daftar_harga_semua_buku.json")

# --- MENU 6: DAFTAR HARGA PER KATEGORI ---
def list_price_by_category():
    conn = connect()
    cur = conn.cursor()

    # Ambil kategori unik
    cur.execute("SELECT DISTINCT category FROM books")
    categories = [row[0] for row in cur.fetchall()]

    print("\n=== PILIH KATEGORI UNTUK MELIHAT HARGA ===\n")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    try:
        choice = int(input("\nMasukkan nomor kategori: "))
        category = categories[choice - 1]
    except:
        print("Pilihan tidak valid!")
        return

    # Ambil judul + harga sesuai kategori
    cur.execute("SELECT title, price FROM books WHERE category=?", (category,))
    rows = cur.fetchall()
    conn.close()

    print(f"\n=== DAFTAR HARGA BUKU DI KATEGORI {category} ===\n")
    for title, price in rows:
        print(f"- {title} | {price}")

    print("\nTotal:", len(rows))

    # Simpan ke JSON
    data = [{"title": title, "price": price} for title, price in rows]
    filename = f"daftar_harga_kategori_{category}.json"
    save_json(data, filename)

# --- MENU 7: RATA-RATA HARGA PER KATEGORI ---
def average_price_per_category():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT category, price FROM books")
    rows = cur.fetchall()
    conn.close()

    categories = {}

    for category, price in rows:
        value = float(price.replace("£", ""))
        categories.setdefault(category, []).append(value)

    print("\n=== RATA-RATA HARGA PER KATEGORI ===\n")

    result = []
    for category, prices in categories.items():
        avg_price = sum(prices) / len(prices)
        print(f"{category}: £{avg_price:.2f}")
        result.append({"category": category, "average_price": avg_price})

    save_json(result, "rata_rata_per_kategori.json")

# --- MENU 8: RATING SEMUA BUKU ---    
def rating_all_books():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT title, rating FROM books")
    rows = cur.fetchall()
    conn.close()

    print("\n=== RATING SEMUA BUKU ===\n")
    for title, rating in rows:
        print(f"- {title} | Rating: {rating}")
    print("\nTotal:", len(rows))

    # simpan ke JSON
    data = [{"title": title, "rating": rating} for title, rating in rows]
    save_json(data, "rating_semua_buku.json")

# --- MENU 9: RATING PER KATEGORI ---
def rating_by_category():
    conn = connect()
    cur = conn.cursor()

    # Ambil kategori unik
    cur.execute("SELECT DISTINCT category FROM books")
    categories = [row[0] for row in cur.fetchall()]

    print("\n=== PILIH KATEGORI UNTUK MELIHAT RATING ===\n")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")

    # Input pilihan user
    try:
        choice = int(input("\nMasukkan nomor kategori: "))
        category = categories[choice - 1]
    except:
        print("Pilihan tidak valid!")
        return

    # Ambil data judul + rating
    cur.execute("SELECT title, rating FROM books WHERE category=?", (category,))
    rows = cur.fetchall()
    conn.close()

    print(f"\n=== RATING BUKU DI KATEGORI {category} ===\n")
    for title, rating in rows:
        print(f"- {title} | Rating: {rating}")
    print("\nTotal:", len(rows))

    # Simpan ke JSON
    data = [{"title": title, "rating": rating} for title, rating in rows]
    filename = f"rating_kategori_{category}.json"
    save_json(data, filename)

# === MENU UTAMA ===
def menu():
    while True:
        print("""
===============================
 PROGRAM DATA BUKU SCRAPING
===============================
1. Daftar semua buku
2. Jumlah semua buku
3. Daftar buku per kategori
4. Jumlah buku per kategori
5. Daftar harga semua buku
6. Daftar harga per kategori
7. Rata-rata harga per kategori
8. Rating semua buku
9. Rating per kategori
0. Keluar
""")

        choice = input("Pilih menu: ")

        if choice == "1":
            list_all_books()
        elif choice == "2":
            count_all_books()
        elif choice == "3":
            list_by_category()
        elif choice == "4":
            count_by_category()
        elif choice == "5":
            list_all_prices()
        elif choice == "6":
            list_price_by_category()
        elif choice == "7":
            average_price_per_category()
        elif choice == "8":
            rating_all_books()
        elif choice == "9":
            rating_by_category()
        elif choice == "0":
            print("Keluar...")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu()
