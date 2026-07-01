from flask import Flask,request,jsonify
app=Flask(__name__)
tasks=[]

@app.post("/tasks")
def create():
    d=request.json
    t={"id":len(tasks)+1,"title":d["title"],"status":"Pending"}
    tasks.append(t)
    return jsonify(t),201

@app.get("/tasks")
def all():
    return jsonify(tasks)

@app.get("/tasks/<int:i>")
def one(i):
    return jsonify(next((x for x in tasks if x["id"]==i),{}))

@app.put("/tasks/<int:i>")
def update(i):
    d=request.json
    for t in tasks:
        if t["id"]==i:
            t["status"]=d.get("status",t["status"])
            return jsonify(t)
    return {},404

@app.delete("/tasks/<int:i>")
def delete(i):
    global tasks
    tasks=[t for t in tasks if t["id"]!=i]
    return {"message":"Deleted"}

if __name__=="__main__":
    app.run(debug=True)
