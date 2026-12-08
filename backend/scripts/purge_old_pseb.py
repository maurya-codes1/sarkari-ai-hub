import sqlite3

conn = sqlite3.connect('backend/db/sarkari_core.db')
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

try:
    conn.execute("BEGIN TRANSACTION")
    
    # 1. cross_surface_question_usage
    cur.execute("""
        DELETE FROM cross_surface_question_usage 
        WHERE question_id IN (SELECT question_id FROM questions WHERE board_id = 'pseb-punjab')
    """)
    print("Deleted cross_surface_question_usage rows:", cur.rowcount)

    # 2. question_versions
    cur.execute("""
        DELETE FROM question_versions 
        WHERE question_id IN (SELECT question_id FROM questions WHERE board_id = 'pseb-punjab')
    """)
    print("Deleted question_versions rows:", cur.rowcount)

    # 3. questions
    cur.execute("DELETE FROM questions WHERE board_id = 'pseb-punjab'")
    print("Deleted questions rows:", cur.rowcount)

    # 4. notes
    cur.execute("DELETE FROM notes WHERE note_id LIKE 'note-pseb-%'")
    print("Deleted notes rows:", cur.rowcount)

    conn.commit()
    print("Transaction committed successfully.")
except Exception as e:
    conn.rollback()
    print("Error during purge:", e)
    raise

# Verify FK and integrity
cur.execute("PRAGMA foreign_key_check")
fk_errors = cur.fetchall()
print("FK check errors:", len(fk_errors))

cur.execute("PRAGMA integrity_check")
integrity = cur.fetchone()[0]
print("Integrity check:", integrity)

cur.execute("SELECT count(*) FROM questions WHERE board_id = 'pseb-punjab'")
print("Remaining PSEB questions:", cur.fetchone()[0])

cur.execute("SELECT count(*) FROM questions")
print("Total remaining questions in DB:", cur.fetchone()[0])

conn.close()
