from flask import Flask, render_template, request, redirect, url_for, session, jsonify, send_file
from functools import wraps
import pandas as pd
from database import init_db, authenticate, get_students, get_admissions, get_placements, get_resources, get_dashboard_data
from ml_models import train_models, predict_student_risk, predict_placement, forecast_admissions, predict_resource_demand
from ai_engine import ask_buddy
from reports import make_pdf_report

app=Flask(__name__)
app.secret_key="management-buddy-demo-secret"
init_db()
models=train_models()

def login_required(f):
    @wraps(f)
    def wrapped(*args,**kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*args,**kwargs)
    return wrapped

@app.route("/",methods=["GET"])
def index():
    return redirect(url_for("dashboard") if "user" in session else url_for("login"))

@app.route("/login",methods=["GET","POST"])
def login():
    error=None
    if request.method=="POST":
        user=authenticate(request.form.get("username",""),request.form.get("password",""))
        if user:
            session["user"]=user
            return redirect(url_for("dashboard"))
        error="Invalid username or password."
    return render_template("login.html",error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    data=get_dashboard_data()
    return render_template("dashboard.html",data=data,user=session["user"])

@app.route("/students")
@login_required
def students():
    rows=get_students()
    records=[]
    for r in rows:
        risk=predict_student_risk(models["risk"],r[4],r[5],r[6])
        placement=predict_placement(models["placement"],r[7],r[4],r[8])
        records.append({"student_id":r[0],"name":r[1],"department":r[2],"year":r[3],
                        "attendance":r[4],"internal_marks":r[5],"assignment_score":r[6],
                        "cgpa":r[7],"skills_score":r[8],"risk":risk,"placement":round(placement,1)})
    return render_template("students.html",students=records,user=session["user"])

@app.route("/admissions")
@login_required
def admissions():
    rows=get_admissions()
    df=pd.DataFrame(rows,columns=["year","applications","admitted"])
    forecast=forecast_admissions(models["admission"],df)
    return render_template("admissions.html",rows=rows,forecast=round(forecast),user=session["user"])

@app.route("/placements")
@login_required
def placements():
    students=get_students()
    rows=get_placements()
    p={r[0]:r[1] for r in rows}
    records=[]
    for s in students:
        records.append({"id":s[0],"name":s[1],"department":s[2],"cgpa":s[7],
                        "skills":s[8],"probability":round(predict_placement(models["placement"],s[7],s[4],s[8]),1),
                        "placed":p.get(s[0],0)})
    rate=sum(p.values())/len(p)*100 if p else 0
    return render_template("placements.html",records=records,rate=round(rate,1),user=session["user"])

@app.route("/resources")
@login_required
def resources():
    rows=get_resources()
    records=[]
    for r in rows:
        demand=round(predict_resource_demand(models["resource"],r[4],r[3]))
        records.append({"id":r[0],"name":r[1],"category":r[2],"capacity":r[3],"usage":r[4],"demand":demand})
    return render_template("resources.html",resources=records,user=session["user"])

@app.route("/ai-buddy",methods=["GET","POST"])
@login_required
def ai_buddy():
    answer=None
    question=""
    if request.method=="POST":
        question=request.form.get("question","")
        answer=ask_buddy(question,get_dashboard_data(),get_students(),get_admissions(),get_resources())
    return render_template("ai_buddy.html",answer=answer,question=question,user=session["user"])

@app.route("/reports")
@login_required
def reports():
    path=make_pdf_report(get_dashboard_data())
    return send_file(path,as_attachment=True,download_name="Management_Buddy_Report.pdf")

@app.route("/api/chart-data")
@login_required
def chart_data():
    data=get_dashboard_data()
    return jsonify({
        "departments":data["department_counts"],
        "admissions_years":data["admission_years"],
        "admissions_values":data["admission_values"]
    })

if __name__=="__main__":
    app.run(host="127.0.0.1",port=5000,debug=True)
