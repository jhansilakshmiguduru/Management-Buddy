import sqlite3, hashlib
from pathlib import Path
import pandas as pd
DB=Path(__file__).parent/"college_management.db"

def conn(): return sqlite3.connect(DB)
def hp(x): return hashlib.sha256(x.encode()).hexdigest()

def init_db():
    with conn() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,username TEXT UNIQUE,password TEXT,name TEXT,role TEXT,student_id TEXT);
        CREATE TABLE IF NOT EXISTS students(student_id TEXT PRIMARY KEY,name TEXT,department TEXT,year INTEGER,attendance REAL,internal_marks REAL,assignment_score REAL,cgpa REAL,skills_score REAL);
        CREATE TABLE IF NOT EXISTS admissions(year INTEGER PRIMARY KEY,applications INTEGER,admitted INTEGER);
        CREATE TABLE IF NOT EXISTS placements(student_id TEXT PRIMARY KEY,placed INTEGER);
        CREATE TABLE IF NOT EXISTS resources(id INTEGER PRIMARY KEY,resource_name TEXT,category TEXT,capacity INTEGER,current_usage INTEGER);
        """)
        if c.execute("SELECT COUNT(*) FROM students").fetchone()[0]==0: seed(c)
        if c.execute("SELECT COUNT(*) FROM users").fetchone()[0]==0:
            users=[("admin","admin123","System Admin","admin",None),("principal","principal123","College Principal","principal",None),("faculty","faculty123","Faculty Member","faculty",None),("student","student123","Demo Student","student","STU001")]
            c.executemany("INSERT INTO users(username,password,name,role,student_id) VALUES(?,?,?,?,?)",users)
        c.commit()

def seed(c):
    depts=["CSE","CSM","ECE","EEE","MECH"]; rows=[]
    for i in range(1,101):
        dep=depts[(i-1)%5]
        rows.append((f"STU{i:03d}",f"Student {i}",dep,(i-1)%4+1,55+(i*7)%44,45+(i*13)%53,50+(i*11)%49,round(5.2+((i*17)%43)/10,2),45+(i*19)%55))
    c.executemany("INSERT INTO students VALUES(?,?,?,?,?,?,?,?,?)",rows)
    c.executemany("INSERT INTO admissions VALUES(?,?,?)",[(2022,4200,2800),(2023,4600,3000),(2024,5100,3300),(2025,5500,3600),(2026,5900,3900)])
    c.executemany("INSERT INTO placements VALUES(?,?)",[(f"STU{i:03d}",1 if i%4 else 0) for i in range(1,101)])
    c.executemany("INSERT INTO resources VALUES(?,?,?,?,?)",[(1,"Computer Labs","Laboratory",300,248),(2,"Classrooms","Academic",1200,1040),(3,"Projectors","Equipment",80,68),(4,"Networking Devices","Equipment",100,72),(5,"Laboratory Systems","Equipment",400,355)])

def authenticate(username,password):
    with conn() as c:r=c.execute("SELECT id,username,name,role,student_id FROM users WHERE username=? AND password=?",(username,password)).fetchone()
    return {"id":r[0],"username":r[1],"name":r[2],"role":r[3],"student_id":r[4]} if r else None

def get_students():
    with conn() as c:return c.execute("SELECT * FROM students").fetchall()
def get_admissions():
    with conn() as c:return c.execute("SELECT * FROM admissions ORDER BY year").fetchall()
def get_placements():
    with conn() as c:return c.execute("SELECT * FROM placements").fetchall()
def get_resources():
    with conn() as c:return c.execute("SELECT * FROM resources").fetchall()

def get_dashboard_data():
    s=get_students(); a=get_admissions(); p=get_placements()
    df=pd.DataFrame(s,columns=["student_id","name","department","year","attendance","internal_marks","assignment_score","cgpa","skills_score"])
    ad=pd.DataFrame(a,columns=["year","applications","admitted"])
    plc=pd.DataFrame(p,columns=["student_id","placed"])
    alerts=[]
    high=int(((df.attendance<65)&(df.internal_marks<60)).sum())
    if high: alerts.append(f"{high} students show potential academic risk.")
    if plc.placed.mean()<.75: alerts.append("Placement performance requires attention.")
    return {"students":len(df),"attendance":df.attendance.mean(),"placement":plc.placed.mean()*100,
            "applications":int(ad.iloc[-1].applications),"department_counts":df.department.value_counts().to_dict(),
            "admission_years":ad.year.tolist(),"admission_values":ad.applications.tolist(),"alerts":alerts}
