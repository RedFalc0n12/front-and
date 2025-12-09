function alavanca() {
    // pega todos os inputs com a classe 'txt'
    let inputs = document.getElementsByClassName('txt');
    let deletar = document.getElementsByClassName("deletar")
    // alterna o estado de cada input
    for (let i = 0; i < inputs.length; i++) {
        inputs[i].disabled = !inputs[i].disabled
    }
    /* for (let i = 0; i < deletar.length; i++) {
        deletar[i].disabled = !deletar[i].disabled;
    } */

    // pega o botão salvar
    let input_save = document.getElementById("salvar");

    // se pelo menos um input estiver habilitado, habilita o botão salvar
    if (inputs.length > 0 && !inputs[0].disabled) {
        input_save.disabled = false;

    } else {
        input_save.disabled = true;

    }
}
function delet(id) {
    let inputs_delet = document.getElementById(id)
    //inputs_delet.disabled = !inputs_delet.disabled
    if (inputs_delet.disabled == true) {
        inputs_delet.innerHTML = ""
        document.getElementById("editar").click()
        document.getElementById("salvar").click()
    }

}

