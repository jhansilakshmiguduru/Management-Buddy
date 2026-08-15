def ask_buddy(question,dashboard,students,admissions,resources):
    q=question.lower()
    if "risk" in q or "at risk" in q:
        high=[s[1] for s in students if s[4]<65 and s[5]<60]
        return f"I identified {len(high)} potential academic-risk students. Priority cases: {', '.join(high[:10]) or 'none'}. Faculty should review attendance, internal marks and assignments."
    if "admission" in q:
        vals=[x[1] for x in admissions]; growth=(vals[-1]-vals[0])/vals[0]*100
        return f"Applications increased from {vals[0]} to {vals[-1]}, an overall sample growth of {growth:.1f}%. The trend supports proactive admission outreach and capacity planning."
    if "resource" in q or "lab" in q:
        busy=[f"{r[1]} ({r[4]}/{r[3]})" for r in resources if r[4]/r[3]>=.85]
        return "High-utilization resources: "+(", ".join(busy) if busy else "none in the current sample")+"."
    if "placement" in q:
        ready=sum(1 for s in students if s[7]>=7 and s[8]>=65)/len(students)*100
        return f"About {ready:.1f}% of sample students meet the demonstration placement-readiness threshold. Focus training on skill gaps and students with lower CGPA/skills."
    if "performance" in q:
        avg=sum(s[5] for s in students)/len(students)
        return f"Average internal marks are {avg:.1f}. Students combining low attendance and low assessment performance should receive targeted support."
    return "Ask me about academic risk, admissions, placements, resources, student performance, or college planning."
