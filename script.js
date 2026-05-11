async function cadastrar(){

const nome = document.getElementById("nome").value
const email = document.getElementById("email").value
const senha = document.getElementById("senha").value

const resposta = await fetch("http://localhost:5000/cadastro",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({
nome:nome,
email:email,
senha:senha
})

})

const dados = await resposta.json()

alert(dados.mensagem)

}


async function login(){

const email = document.getElementById("email").value
const senha = document.getElementById("senha").value

const resposta = await fetch("http://localhost:5000/login",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({
email:email,
senha:senha
})

})

const dados = await resposta.json()

if(resposta.status == 200){

alert("Login realizado")

window.location.href = "home.html"

}else{

alert(dados.mensagem)

}

}

async function criarAnuncio(){

const titulo = document.getElementById("titulo").value
const descricao = document.getElementById("descricao").value
const preco = document.getElementById("preco").value
const cidade = document.getElementById("cidade").value

const resposta = await fetch("http://localhost:5000/anuncios",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({
titulo:titulo,
descricao:descricao,
preco:preco,
cidade:cidade
})

})

const dados = await resposta.json()

alert(dados.mensagem)

}

async function carregarAnuncios(){

const resposta = await fetch("http://localhost:5000/anuncios")
const anuncios = await resposta.json()

const lista = document.getElementById("lista")

if(lista){

lista.innerHTML = ""

anuncios.forEach(a => {

lista.innerHTML += `
<div>
<h3>${a.titulo}</h3>
<p>${a.descricao}</p>
<p>R$ ${a.preco}</p>
<p>${a.cidade}</p>
<hr>
</div>
`

})

}

}

function irParaCriar(){
window.location.href = "criar-anuncio.html"
}