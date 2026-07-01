"use client";
import {useEffect,useState} from "react";
export default function Home(){
const [tasks,setTasks]=useState([]);
const [title,setTitle]=useState("");
const load=()=>fetch("http://localhost:5000/tasks").then(r=>r.json()).then(setTasks);
useEffect(load,[]);
const add=async()=>{
 await fetch("http://localhost:5000/tasks",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({title})});
 setTitle("");load();
}
return <main style={{padding:20}}>
<h1>Simple Task App</h1>
<input value={title} onChange={e=>setTitle(e.target.value)} placeholder="Task"/>
<button onClick={add}>Add</button>
<ul>{tasks.map(t=><li key={t.id}>{t.title} - {t.status}</li>)}</ul>
</main>
}
