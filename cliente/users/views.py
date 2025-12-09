from main import app
from flask import render_template, request, redirect, url_for,session
from hashlib import sha256
import json, os, random,jsonify

@app.route("/")
def index():
    return redirect(url_for("cadastro"))

@app.route("/cadastro", methods=["GET","POST"])
def cadastro():
    if request.method == "POST":
        usuario = request.form["usuario"]
        email = request.form["email"]
        senha = request.form["senha"]
        nascimento = request.form["nascimento"]
    
    
        novo_usuario = {
            "_id": sha256((email+nascimento+str(random.randint(0,2**40))).encode("ascii")).hexdigest(),
            "usuario": usuario,
            "email": email,
            "senha": sha256(senha.encode("ascii")).hexdigest(),
            "nascimento": nascimento,
            "tarefas" :[]
        }

        # se o arquivo não existir, cria
        if not os.path.exists("usuarios.json"):
            with open("usuarios.json", "w", encoding="utf-8") as arquivo:
                json.dump({"usuarios": []}, arquivo, indent=2, ensure_ascii=False)

        # carrega usuarios existentes
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if "usuarios" in dados:
            for u in dados["usuarios"]:
                if usuario == u["usuario"] and u["email"] == email:
                    mensagem = "email e usuario ja cadastrados"
                    return render_template("cadastro.html", mensagem=mensagem)

        # adiciona novo usuário
        dados["usuarios"].append(novo_usuario)

        # salva de volta
        with open("usuarios.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=2, ensure_ascii=False)

        return redirect(url_for("login"))

    # se for GET, mostra o formulário
    return render_template("cadastro.html")


@app.route("/login", methods=["GET","POST"])
def login():
    
    if request.method == "POST":
        usuario = request.form["usuario"]
        senha = request.form["senha"]
        
        # carrega usuarios existentes
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        
        if "usuarios" in dados:
            for u in dados["usuarios"]:
                if u["usuario"] == usuario and u["senha"] == sha256(senha.encode("ascii")).hexdigest():
                    session["id_usuario"] = u["_id"] # guarda na sessão
                    return redirect(url_for("tarefas"))
        
        # se não encontrar, retorna erro
        return render_template("login.html",erro = "usuario ou senha não encontrado")

    # se for GET, mostra o formulário de login
    return render_template("login.html")


@app.route("/tarefas", methods=["GET","POST"])
def tarefas():
    id_usuario = session.get("id_usuario")
    if not id_usuario:
        return redirect(url_for("login"))
   
    usuario = None
    tarefas = []
    
    with open("usuarios.json", "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    
        
    # POST: adiciona nova tarefa
    if request.method == "POST":
        try:
            criar = request.form["criar"]
        except KeyError:
            print("criar esta sem valor")
        # pega lista dos recursos do formulario    
        editar=[]
        
        for i in request.form.items():
            editar.append(i)
            print(editar)
        
        for u in dados["usuarios"]:
            if u["_id"] == id_usuario:
                #nome do usuario na pagina
                usuario = u["usuario"]
                #adiciona as tarefas no arquivo json
                item_id = len(u.setdefault("tarefas"))
                # posta uma nova tarefa caso criar tenha um valor
                try:
                    u.setdefault("tarefas", []).append({item_id:criar})
                    #mantém apenas os dicionários cujo valor não está vazio
                    u["tarefas"] = [t for t in u["tarefas"] if list(t.values())[0] != ""]
                except:
                    print("")

                #atualizar os valores da tabela com base no id
                
                    # carrega usuarios existentes
                    
                try:
                    tarefa = u.setdefault("tarefas", [])
                    print(tarefa)
                    for l in tarefa:
                        for i , t in l.items():    
                            print(i, ":", t) 
                            for _id,_tarefa in editar:
                                print(_id,_tarefa)  
                                if i == _id:
                                    if t != _tarefa:
                                        l.update({_id:_tarefa})
                    #mantém apenas os dicionários cujo valor não está vazio
                    u["tarefas"] = [t for t in u["tarefas"] if list(t.values())[0] != ""]
                                    
                except:
                    print("error")                      
                                            
                
                    #lanço as tarefas pela ultima criação
                tarefas = u["tarefas"]
                #
    
                
                
                
        
        # salva de volta no arquivo
        with open("usuarios.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=2, ensure_ascii=False)

    # GET: apenas mostra tarefas
    else:
        for u in dados["usuarios"]:
            if u["_id"] == id_usuario:
                usuario = u["usuario"]
                
                #lanço as tarefas na pagina pelo json
                tarefas = u.get("tarefas", [])
          
        
    return render_template("tarefas.html", usuario=usuario, tarefas=tarefas)

