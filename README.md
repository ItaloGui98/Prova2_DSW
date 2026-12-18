Questão 1° - e) A migração foi gerada porque o Django também acompanha metadados dos campos, como os validadores, não apenas alguma mudança na estrutura física do model. Já no admin, as regras passarama a valer pois o django cria forms do model de forma automática, etão ao validar executa os validadores declarados nos campos.

Questão 2° - e) O uso do CSRF token evita ataques CSRF ou XSRF, ou seja, algumas solicitações maliciósas que usam a sessão autenticada do usuário de forma não autorizada. sem o consentimento dele. De forma prática, ele bloqueia efeitos da ação que dependem de enviar comandos (POST, PUT, GET).

Questão 4°) - f) Para evitar que o projeto seja excluido apenas ao abrir alguma página, onde apenas o envio do formulário com método POST executa o objeto internamente.

Questão 5°) - h) Porque somente ocultando no html, acessando pela url correta o usuário não logado vai ter acesso do mesmo jeito, por isso são necessários o LoginRequiredMixin e AutorRequiredMixin que verificam a autenticação e autoria.

