async function load(){
let r=await fetch('/users'); let d=await r.json();
document.getElementById('users').innerHTML=d.map(u=>`<div class='user'>${u[1]} - ${u[2]?'Available':'Busy'} <button onclick='toggle(${u[0]})'>Toggle</button></div>`).join('');
}
async function toggle(id){await fetch('/toggle/'+id);load();}
load();