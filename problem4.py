import json
with open("students.json", "r", encoding="utf-8") as f:
    students = json.load(f)
best={}
som=0
sum=0
worst={}
for i in students:
    sum+=i["grade"]
    if i["grade"]>som:
        som=i['grade']
for i in students:
    if i['grade']==som:
        best=i
        

for i in students:
    if i["grade"]<som:
        som=i['grade']
for i in students:
    if i['grade']==som:
        worst=i





average=sum/len(students)

# # 5. Natijani chiqarish
print(f"Eng yaxshi talaba: {best['name']} — {best['grade']}")
print(f"Eng past baho: {worst['name']} — {worst['grade']}")
print(f"O'rtacha baho: {average}")