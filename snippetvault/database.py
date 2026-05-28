"""
Database operations for SnippetVault
"""
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from pathlib import Path


class SnippetDatabase:
    """SQLite database handler for code snippets"""
    
    def __init__(self, db_path: Optional[str] = None):
        if db_path is None:
            # Store in user's home directory
            home = Path.home()
            config_dir = home / ".snippetvault"
            config_dir.mkdir(exist_ok=True)
            db_path = config_dir / "snippets.db"
        
        self.db_path = str(db_path)
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection with row factory"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Initialize database tables"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Snippets table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS snippets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    code TEXT NOT NULL,
                    language TEXT NOT NULL,
                    description TEXT,
                    tags TEXT,
                    usage_count INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Tags table for better tag management
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    usage_count INTEGER DEFAULT 0
                )
            """)
            
            # Snippet-Tag relationship table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS snippet_tags (
                    snippet_id INTEGER,
                    tag_id INTEGER,
                    FOREIGN KEY (snippet_id) REFERENCES snippets(id) ON DELETE CASCADE,
                    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE,
                    PRIMARY KEY (snippet_id, tag_id)
                )
            """)
            
            conn.commit()
    
    def add_snippet(self, title: str, code: str, language: str, 
                    description: str = "", tags: List[str] = None) -> int:
        """Add a new snippet and return its ID"""
        tags_str = ",".join(tags) if tags else ""
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO snippets (title, code, language, description, tags)
                VALUES (?, ?, ?, ?, ?)
            """, (title, code, language, description, tags_str))
            
            snippet_id = cursor.lastrowid
            
            # Add tags
            if tags:
                for tag in tags:
                    tag = tag.strip().lower()
                    if tag:
                        # Insert or update tag
                        cursor.execute("""
                            INSERT INTO tags (name) VALUES (?)
                            ON CONFLICT(name) DO UPDATE SET usage_count = usage_count + 1
                        """, (tag,))
                        
                        # Get tag id
                        cursor.execute("SELECT id FROM tags WHERE name = ?", (tag,))
                        tag_id = cursor.fetchone()[0]
                        
                        # Link snippet to tag
                        cursor.execute("""
                            INSERT OR IGNORE INTO snippet_tags (snippet_id, tag_id)
                            VALUES (?, ?)
                        """, (snippet_id, tag_id))
            
            conn.commit()
            return snippet_id
    
    def get_snippet(self, snippet_id: int) -> Optional[Dict]:
        """Get a snippet by ID"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM snippets WHERE id = ?
            """, (snippet_id,))
            
            row = cursor.fetchone()
            if row:
                return dict(row)
            return None
    
    def update_snippet(self, snippet_id: int, **kwargs) -> bool:
        """Update snippet fields"""
        allowed_fields = ['title', 'code', 'language', 'description', 'tags']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        
        if not updates:
            return False
        
        updates['updated_at'] = datetime.now().isoformat()
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Build dynamic query
            fields = ", ".join([f"{k} = ?" for k in updates.keys()])
            values = list(updates.values()) + [snippet_id]
            
            cursor.execute(f"""
                UPDATE snippets SET {fields} WHERE id = ?
            """, values)
            
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_snippet(self, snippet_id: int) -> bool:
        """Delete a snippet by ID"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM snippets WHERE id = ?", (snippet_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def increment_usage(self, snippet_id: int):
        """Increment usage count for a snippet"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE snippets SET usage_count = usage_count + 1
                WHERE id = ?
            """, (snippet_id,))
            conn.commit()
    
    def search_snippets(self, query: str = "", language: str = "", 
                        tags: List[str] = None, limit: int = 50) -> List[Dict]:
        """Search snippets with filters"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            sql = "SELECT * FROM snippets WHERE 1=1"
            params = []
            
            if query:
                sql += " AND (title LIKE ? OR code LIKE ? OR description LIKE ?)"
                like_query = f"%{query}%"
                params.extend([like_query, like_query, like_query])
            
            if language:
                sql += " AND language = ?"
                params.append(language.lower())
            
            if tags:
                tag_conditions = " OR ".join(["tags LIKE ?" for _ in tags])
                sql += f" AND ({tag_conditions})"
                for tag in tags:
                    params.append(f"%{tag}%")
            
            sql += " ORDER BY usage_count DESC, created_at DESC LIMIT ?"
            params.append(limit)
            
            cursor.execute(sql, params)
            return [dict(row) for row in cursor.fetchall()]
    
    def list_languages(self) -> List[str]:
        """Get all unique languages"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT DISTINCT language FROM snippets ORDER BY language
            """)
            return [row[0] for row in cursor.fetchall()]
    
    def list_tags(self) -> List[Dict]:
        """Get all tags with usage counts"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT name, usage_count FROM tags ORDER BY usage_count DESC
            """)
            return [dict(row) for row in cursor.fetchall()]
    
    def get_stats(self) -> Dict:
        """Get database statistics"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Total snippets
            cursor.execute("SELECT COUNT(*) FROM snippets")
            total_snippets = cursor.fetchone()[0]
            
            # Total tags
            cursor.execute("SELECT COUNT(*) FROM tags")
            total_tags = cursor.fetchone()[0]
            
            # Most used language
            cursor.execute("""
                SELECT language, COUNT(*) as count FROM snippets
                GROUP BY language ORDER BY count DESC LIMIT 1
            """)
            row = cursor.fetchone()
            top_language = row[0] if row else None
            
            # Most used snippet
            cursor.execute("""
                SELECT title, usage_count FROM snippets
                ORDER BY usage_count DESC LIMIT 1
            """)
            row = cursor.fetchone()
            top_snippet = {"title": row[0], "usage_count": row[1]} if row else None
            
            return {
                "total_snippets": total_snippets,
                "total_tags": total_tags,
                "top_language": top_language,
                "top_snippet": top_snippet
            }
    
    def export_data(self, filepath: str):
        """Export all snippets to JSON"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM snippets")
            snippets = [dict(row) for row in cursor.fetchall()]
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(snippets, f, indent=2, ensure_ascii=False)
    
    def import_data(self, filepath: str):
        """Import snippets from JSON"""
        with open(filepath, 'r', encoding='utf-8') as f:
            snippets = json.load(f)
        
        imported = 0
        for snippet in snippets:
            try:
                tags = snippet.get('tags', '').split(',') if snippet.get('tags') else []
                self.add_snippet(
                    title=snippet.get('title', 'Untitled'),
                    code=snippet.get('code', ''),
                    language=snippet.get('language', 'text'),
                    description=snippet.get('description', ''),
                    tags=tags
                )
                imported += 1
            except Exception:
                continue
        
        return imported
