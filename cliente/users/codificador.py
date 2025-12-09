from hashlib import sha256
import time, random,json
thisdict = (('salvar', 'SALVAR'),
              ('0', 'fezz'),
                ('1', ''),
                  ('2', '')
                    )
""" senha = "2"
#def codificar(senha):
    
print(sha256(senha.encode("ascii"))) """
# carrega usuarios existentes
with open("usuarios.json", "r", encoding="utf-8") as f:
    dados = json.load(f)

for u in dados["usuarios"]:
    tarefa = u.setdefault("tarefas", [])
    print(tarefa)
    for l in tarefa:
        for i , t in l.items():    
            print(i, ":", t) 
            for _id,_tarefa in thisdict:
                print(_id,_tarefa)  
                if i == _id:
                    if t != _tarefa:
                        l.update({_id:_tarefa})
                    else:
                        # mantém apenas os dicionários cujo valor não está vazio
                        u["tarefas"] = [t for t in u["tarefas"] if list(t.values())[0] != ""]
                       

                        with open("usuarios.json", "w", encoding="utf-8") as f:
                                    json.dump(dados, f, indent=2, ensure_ascii=False)    

