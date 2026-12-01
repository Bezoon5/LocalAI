import tempfile
from pathlib import Path
import core

def test_chat_and_document():
    with tempfile.TemporaryDirectory() as d:
        old=core.DATA;core.DATA=Path(d)
        try:
            db=core.database();cid=core.new_chat(db)
            core.add_message(db,cid,'user','Hello');core.add_message(db,cid,'assistant','Hi')
            assert [m['content'] for m in core.history(db,cid)]==['Hello','Hi']
            p=Path(d)/'sample.txt';p.write_text('spectral cytometry test',encoding='utf-8')
            core.index_document(db,p)
            assert core.search_docs(db,'spectral cytometry')
            db.close()
        finally:core.DATA=old

def test_no_match():
    with tempfile.TemporaryDirectory() as d:
        old=core.DATA;core.DATA=Path(d)
        try:
            db=core.database();assert core.search_docs(db,'unknown')==[];db.close()
        finally:core.DATA=old
