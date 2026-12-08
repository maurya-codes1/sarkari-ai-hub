import sqlite3

conn = sqlite3.connect('backend/db/sarkari_core.db')
cur = conn.cursor()

cur.execute("SELECT count(*) FROM questions WHERE board_id = 'pseb-punjab'")
print('Existing PSEB questions:', cur.fetchone()[0])

for table in ['question_versions', 'cross_surface_question_usage', 'paper_questions', 'question_tags', 'question_fingerprints']:
    try:
        cur.execute(f"SELECT count(*) FROM {table} WHERE question_id IN (SELECT question_id FROM questions WHERE board_id = 'pseb-punjab')")
        print(f'{table}: {cur.fetchone()[0]}')
    except Exception as e:
        print(f'{table}: error - {e}')

cur.execute("SELECT count(*) FROM notes WHERE note_id LIKE 'note-pseb-%'")
print('PSEB notes:', cur.fetchone()[0])
conn.close()
