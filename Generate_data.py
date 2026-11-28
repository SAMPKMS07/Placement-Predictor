import pandas as pd
import random
random.seed(42)
rows = []
for i in range(500):
    cgpa = round(random.uniform(5.0, 10.0), 2)
    skills = random.randint(1, 10)
    internships = random.randint(0, 3)
    # Simple logic: high CGPA + skills = placed
    placed = 1 if (cgpa*0.6 + skills*0.5 + internships*0.8) > 7 else 0
    rows.append([cgpa, skills, internships, placed])
pd.DataFrame(rows, columns=["CGPA","Skills","Internships","Placed"]).to_csv("data.csv", index=False)
print("data.csv created - 500 rows")
