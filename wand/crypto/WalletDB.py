import sqlite3
import os
from typing import List, Dict, Any, Optional


class WalletDB:
    def __init__(self, db_path: str = "wand_wallets.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS wallets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE,
                    address TEXT NOT NULL,
                    private_key TEXT NOT NULL,
                    chain TEXT NOT NULL,
                    type TEXT NOT NULL, -- 'storage' or 'arbitrary'
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def add_wallet(self, name: str, address: str, private_key: str, chain: str, wallet_type: str):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO wallets (name, address, private_key, chain, type)
                VALUES (?, ?, ?, ?, ?)
            """, (name, address, private_key, chain, wallet_type))

    def get_wallet_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.execute("SELECT * FROM wallets WHERE name = ?", (name,))
            row = cur.fetchone()
            return dict(row) if row else None

    def list_wallets(self, chain: Optional[str] = None) -> List[Dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            if chain:
                cur = conn.execute("SELECT * FROM wallets WHERE chain = ?", (chain,))
            else:
                cur = conn.execute("SELECT * FROM wallets")
            return [dict(row) for row in cur.fetchall()]

    def get_all_wallets(self) -> List[Dict[str, Any]]:
        return self.list_wallets()
