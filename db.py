import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "dataviz.db")
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)


def _dict_factory(cursor, row):
	return {col[0]: row[idx] for idx, col in enumerate(cursor.description)}


@contextmanager
def get_conn(dict_rows: bool = True):
	conn = sqlite3.connect(DB_PATH)
	if dict_rows:
		conn.row_factory = _dict_factory
	try:
		yield conn
		conn.commit()
	finally:
		conn.close()


def init_db() -> None:
	with get_conn(dict_rows=False) as conn:
		cur = conn.cursor()
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS users (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				email TEXT UNIQUE NOT NULL,
				name TEXT NOT NULL,
				password_hash TEXT NOT NULL,
				created_at TEXT NOT NULL
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS datasets (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER NOT NULL,
				name TEXT NOT NULL,
				file_path TEXT NOT NULL,
				created_at TEXT NOT NULL,
				FOREIGN KEY(user_id) REFERENCES users(id)
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS media_posts (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER NOT NULL,
				title TEXT NOT NULL,
				description TEXT,
				media_type TEXT NOT NULL, -- image/pdf/link
				media_path TEXT NOT NULL,
				created_at TEXT NOT NULL,
				FOREIGN KEY(user_id) REFERENCES users(id)
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS likes (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER NOT NULL,
				post_id INTEGER NOT NULL,
				created_at TEXT NOT NULL,
				UNIQUE(user_id, post_id),
				FOREIGN KEY(user_id) REFERENCES users(id),
				FOREIGN KEY(post_id) REFERENCES media_posts(id)
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS comments (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER NOT NULL,
				post_id INTEGER NOT NULL,
				content TEXT NOT NULL,
				created_at TEXT NOT NULL,
				FOREIGN KEY(user_id) REFERENCES users(id),
				FOREIGN KEY(post_id) REFERENCES media_posts(id)
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS feedback (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER,
				rating INTEGER NOT NULL,
				message TEXT,
				created_at TEXT NOT NULL,
				FOREIGN KEY(user_id) REFERENCES users(id)
			)
			"""
		)
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS notifications (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				user_id INTEGER NOT NULL, -- recipient
				type TEXT NOT NULL,       -- like/comment/upload
				ref_id INTEGER,           -- related entity id
				message TEXT NOT NULL,
				is_read INTEGER NOT NULL DEFAULT 0,
				created_at TEXT NOT NULL,
				FOREIGN KEY(user_id) REFERENCES users(id)
			)
			"""
		)


# User helpers

def create_user(email: str, name: str, password_hash: str) -> Tuple[bool, Optional[str]]:
	try:
		with get_conn() as conn:
			conn.execute(
				"INSERT INTO users (email, name, password_hash, created_at) VALUES (?, ?, ?, ?)",
				(email.lower(), name, password_hash, datetime.utcnow().isoformat()),
			)
		return True, None
	except sqlite3.IntegrityError as exc:  # duplicate email
		return False, str(exc)


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
	with get_conn() as conn:
		row = conn.execute("SELECT * FROM users WHERE email = ?", (email.lower(),)).fetchone()
		return row


def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
	with get_conn() as conn:
		row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
		return row


# Dataset helpers

def save_dataset(user_id: int, name: str, file_bytes: bytes) -> str:
	safe_name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{name}"
	path = os.path.join(DATA_DIR, safe_name)
	with open(path, "wb") as f:
		f.write(file_bytes)
	with get_conn() as conn:
		conn.execute(
			"INSERT INTO datasets (user_id, name, file_path, created_at) VALUES (?, ?, ?, ?)",
			(user_id, name, path, datetime.utcnow().isoformat()),
		)
	return path


def list_datasets(user_id: int) -> List[Dict[str, Any]]:
	with get_conn() as conn:
		rows = conn.execute(
			"SELECT * FROM datasets WHERE user_id = ? ORDER BY created_at DESC", (user_id,)
		).fetchall()
		return rows


# Media helpers

def add_media_post(user_id: int, title: str, description: str, media_type: str, media_path: str) -> None:
	with get_conn() as conn:
		cur = conn.execute(
			"INSERT INTO media_posts (user_id, title, description, media_type, media_path, created_at) VALUES (?, ?, ?, ?, ?, ?)",
			(user_id, title, description, media_type, media_path, datetime.utcnow().isoformat()),
		)
		post_id = cur.lastrowid
		# Notify followers/self for demo: create self notification
		conn.execute(
			"INSERT INTO notifications (user_id, type, ref_id, message, created_at) VALUES (?, ?, ?, ?, ?)",
			(user_id, "upload", post_id, f"You uploaded '{title}'", datetime.utcnow().isoformat()),
		)


def list_media_posts(limit: int = 100) -> List[Dict[str, Any]]:
	with get_conn() as conn:
		rows = conn.execute(
			"""
			SELECT mp.*, u.name as author_name
			FROM media_posts mp
			JOIN users u ON u.id = mp.user_id
			ORDER BY mp.created_at DESC
			LIMIT ?
			""",
			(limit,),
		).fetchall()
		return rows


def toggle_like(user_id: int, post_id: int) -> bool:
	with get_conn() as conn:
		existing = conn.execute(
			"SELECT * FROM likes WHERE user_id = ? AND post_id = ?",
			(user_id, post_id),
		).fetchone()
		if existing:
			conn.execute("DELETE FROM likes WHERE id = ?", (existing["id"],))
			return False
		conn.execute(
			"INSERT INTO likes (user_id, post_id, created_at) VALUES (?, ?, ?)",
			(user_id, post_id, datetime.utcnow().isoformat()),
		)
		# Create notification to post owner
		owner = conn.execute("SELECT user_id, title FROM media_posts WHERE id = ?", (post_id,)).fetchone()
		if owner:
			conn.execute(
				"INSERT INTO notifications (user_id, type, ref_id, message, created_at) VALUES (?, ?, ?, ?, ?)",
				(owner["user_id"], "like", post_id, f"Your post '{owner['title']}' received a like", datetime.utcnow().isoformat()),
			)
		return True


def add_comment(user_id: int, post_id: int, content: str) -> None:
	with get_conn() as conn:
		conn.execute(
			"INSERT INTO comments (user_id, post_id, content, created_at) VALUES (?, ?, ?, ?)",
			(user_id, post_id, content, datetime.utcnow().isoformat()),
		)
		owner = conn.execute("SELECT user_id, title FROM media_posts WHERE id = ?", (post_id,)).fetchone()
		if owner:
			conn.execute(
				"INSERT INTO notifications (user_id, type, ref_id, message, created_at) VALUES (?, ?, ?, ?, ?)",
				(owner["user_id"], "comment", post_id, f"New comment on '{owner['title']}'", datetime.utcnow().isoformat()),
			)


def list_comments(post_id: int) -> List[Dict[str, Any]]:
	with get_conn() as conn:
		rows = conn.execute(
			"""
			SELECT c.*, u.name as author_name
			FROM comments c JOIN users u ON u.id = c.user_id
			WHERE c.post_id = ? ORDER BY c.created_at ASC
			""",
			(post_id,),
		).fetchall()
		return rows


# Feedback / Notifications

def add_feedback(user_id: Optional[int], rating: int, message: str) -> None:
	with get_conn() as conn:
		conn.execute(
			"INSERT INTO feedback (user_id, rating, message, created_at) VALUES (?, ?, ?, ?)",
			(user_id, rating, message, datetime.utcnow().isoformat()),
		)


def list_notifications(user_id: int) -> List[Dict[str, Any]]:
	with get_conn() as conn:
		rows = conn.execute(
			"SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC",
			(user_id,),
		).fetchall()
		return rows


def mark_notifications_read(user_id: int) -> None:
	with get_conn() as conn:
		conn.execute("UPDATE notifications SET is_read = 1 WHERE user_id = ?", (user_id,))



