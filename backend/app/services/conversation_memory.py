import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "conversations.db"


class ConversationMemory:
    """
    SQLite-backed persistent conversation storage.
    """

    def __init__(self):
        DB_PATH.parent.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(str(DB_PATH), check_same_thread=False)

        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        self.connection.commit()

    def add_message(self, conversation_id: str, role: str, content: str):
        try:
            self.connection.execute(
                "INSERT INTO messages (conversation_id, role, content) VALUES (?, ?, ?)",
                (conversation_id, role, content),
            )
            self.connection.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Suhbat xabarini saqlashda xatolik yuz berdi: {e}")

    def get_history(self, conversation_id: str):
        try:
            rows = self.connection.execute(
                "SELECT role, content FROM messages WHERE conversation_id = ? ORDER BY id",
                (conversation_id,),
            ).fetchall()
        except sqlite3.Error as e:
            raise RuntimeError(f"Suhbat tarixini o'qishda xatolik yuz berdi: {e}")

        return [{"role": role, "content": content} for role, content in rows]

    def clear(self, conversation_id: str):
        try:
            self.connection.execute(
                "DELETE FROM messages WHERE conversation_id = ?",
                (conversation_id,),
            )
            self.connection.commit()
        except sqlite3.Error as e:
            raise RuntimeError(f"Suhbat tarixini o'chirishda xatolik yuz berdi: {e}")
