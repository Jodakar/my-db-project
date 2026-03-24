"""
Работа с базой данных на флешке (D:)
"""
import sqlite3
import os
from datetime import datetime

# Путь к базе данных на флешке
DB_PATH = "D:/databases/myapp.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    print("✅ База данных инициализирована")

def add_project(name, description):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO projects (name, description) VALUES (?, ?)",
        (name, description)
    )
    
    project_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    print(f"✅ Добавлен проект: {name} (ID: {project_id})")
    return project_id

def list_projects():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM projects ORDER BY created_at DESC")
    projects = cursor.fetchall()
    conn.close()
    
    if not projects:
        print("📁 Нет проектов")
        return
    
    print("\n📁 Список проектов:")
    print("-" * 50)
    for project in projects:
        print(f"ID: {project[0]} | {project[1]}")
        print(f"   Описание: {project[2]}")
        print(f"   Создан: {project[3]}")
        print()

def backup_db():
    backup_dir = "D:/backups"
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"{backup_dir}/backup_{timestamp}.db"
    
    conn = sqlite3.connect(DB_PATH)
    backup_conn = sqlite3.connect(backup_file)
    
    conn.backup(backup_conn)
    
    backup_conn.close()
    conn.close()
    
    print(f"💾 Резервная копия создана: {backup_file}")

if __name__ == "__main__":
    print("=" * 50)
    print("🚀 Управление базой данных на флешке")
    print("=" * 50)
    
    init_db()
    
    add_project("VK Бот", "Бот для автоматизации ВКонтакте")
    add_project("Telegram Бот", "Бот для Telegram")
    add_project("Сайт", "Личный сайт-портфолио")
    
    list_projects()
    
    backup_db()
    
    print("\n✅ Готово! База данных сохранена на флешке в папке databases/")
    print(f"📂 Путь: {DB_PATH}")