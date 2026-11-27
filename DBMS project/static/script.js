function login(){

let role = document.getElementById("role").value;
let username = document.getElementById("username").value;
let password = document.getElementById("password").value;

if(username=="" || password==""){
alert("Please enter login details");
return;
}

if(role=="student"){
window.location="student.html";
}
else{
window.location="faculty.html";
}

}

function logout(){
window.location="index.html";
}

function toggleMenu(){
let x=document.getElementById("sidebar");

if(x.style.display=="block")
x.style.display="none";
else
x.style.display="block";
}

function toggleProfile(){
let x=document.getElementById("profilemenu");

if(x.style.display=="block")
x.style.display="none";
else
x.style.display="block";
}