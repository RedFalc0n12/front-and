const botao = document.getElementById("criar_user");
const campo = document.getElementById("unome");

botao.addEventListener("click", () => {
    campo.required = true; // ativa o required

});
// variável vinda do Python
var mensagem = "{{ mensagem }}";

// mostra alerta
if (mensagem) {
    alert(mensagem);
}