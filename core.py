"""Local Ollama backend and persistent chat history."""
import json
import os
import sqlite3
import urllib.request
from pathlib import Path

OLLAMA='http://127.0.0.1:11434'
DATA=Path(os.getenv('LOCALAI_DATA_DIR',str(Path.home()/'.localai_workbench')))

def database():
    DATA.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(DATA/'chats.sqlite')
    db.executescript('''CREATE TABLE IF NOT EXISTS chats(id INTEGER PRIMARY KEY, title TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY,chat INTEGER NOT NULL,role TEXT NOT NULL,body TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS memories(id INTEGER PRIMARY KEY,note TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS docs(id INTEGER PRIMARY KEY,path TEXT UNIQUE NOT NULL,body TEXT NOT NULL);''')
    return db

def new_chat(db):
    cur=db.execute("INSERT INTO chats(title) VALUES('New conversation')");db.commit();return cur.lastrowid

def add_message(db,chat,role,body):
    db.execute('INSERT INTO messages(chat,role,body) VALUES(?,?,?)',(chat,role,body))
    if role=='user':db.execute("UPDATE chats SET title=? WHERE id=? AND title='New conversation'",(body[:45],chat))
    db.commit()

def history(db,chat):
    return [{'role':r,'content':b} for r,b in db.execute('SELECT role,body FROM messages WHERE chat=? ORDER BY id',(chat,))]

def models():
    with urllib.request.urlopen(OLLAMA+'/api/tags',timeout=5) as r:
        return [x['name'] for x in json.load(r).get('models',[])]

def chat_stream(model,messages,system=''):
    data={'model':model,'messages':([{'role':'system','content':system}] if system else [])+messages,'stream':True}
    req=urllib.request.Request(OLLAMA+'/api/chat',json.dumps(data).encode(),{'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=900) as r:
        for line in r:
            obj=json.loads(line)
            if obj.get('error'):raise RuntimeError(obj['error'])
            text=obj.get('message',{}).get('content','')
            if text:yield text

def extract(path):
    p=Path(path)
    if p.stat().st_size>15_000_000:raise ValueError('Document exceeds 15MB')
    if p.suffix.lower() in ('.txt','.md','.csv','.json','.py','.js','.html','.log'):
        result=p.read_text(encoding='utf-8-sig',errors='replace')
    elif p.suffix.lower()=='.pdf':
        from pypdf import PdfReader
        pdf=PdfReader(str(p))
        if pdf.is_encrypted:raise ValueError('Encrypted PDF unsupported')
        result='\n'.join(x.extract_text() or '' for x in pdf.pages[:100])
    elif p.suffix.lower()=='.docx':
        from docx import Document
        doc=Document(str(p));result='\n'.join([x.text for x in doc.paragraphs]+[' | '.join(c.text for c in row.cells) for t in doc.tables for row in t.rows])
    elif p.suffix.lower()=='.xlsx':
        from openpyxl import load_workbook
        wb=load_workbook(str(p),read_only=True,data_only=True);parts=[]
        for sheet in wb:
            parts.append('Sheet: '+sheet.title)
            for i,row in enumerate(sheet.iter_rows(values_only=True)):
                if i>=1000:break
                parts.append(' | '.join('' if x is None else str(x) for x in row[:30]))
        wb.close();result='\n'.join(parts)
    else:raise ValueError('Unsupported document format')
    if not result.strip():raise ValueError('No extractable text (scanned PDFs need OCR)')
    return result[:100000]

def index_document(db,path):
    text=extract(path)
    db.execute('INSERT INTO docs(path,body) VALUES(?,?) ON CONFLICT(path) DO UPDATE SET body=excluded.body',(str(Path(path).resolve()),text));db.commit()

def search_docs(db,query,limit=3):
    terms=[x.lower() for x in query.split() if len(x)>3][:8]
    rows=db.execute('SELECT path,body FROM docs').fetchall();scored=[]
    for path,body in rows:
        score=sum(body.lower().count(t) for t in terms)
        if score:scored.append((score,path,body[:1800]))
    return [(p,b) for _,p,b in sorted(scored,reverse=True)[:limit]]
