from fastapi import FastAPI
# Importa o módulo de rotas (endpoints) relacionado aos "leitores".
# O 'as leitores_router' cria um apelido (alias) para evitar conflito de nomes
# e deixar claro de qual recurso esse router trata.
from api.routes.leitor import router as leitores_router
# Faz a mesma coisa que a linha acima, mas importa as rotas relacionadas aos "livros".
from api.routes.livros import router as livros_router

# Inicializa a aplicação FastAPI.
# O parâmetro 'title' define o título que aparecerá na documentação automática (Swagger UI),
# que geralmente pode ser acessada adicionando '/docs' à URL principal.
app = FastAPI(title="Biblioteca API Funcionando")

# O decorador @app.get("/") define que a função abaixo dele vai responder
# a requisições do tipo GET (leitura/busca) na rota raiz da API ("/")
@app.get("/")
def home():
    # Retorna um dicionário que o FastAPI converte automaticamente para um objeto JSON.
    # Essa rota serve como um "Health Check" (verificação de saúde) para confirmar que a API está no ar.
    return {"msg":"Biblioteca API funcionando"}
# Conecta (inclui) as rotas de leitores na aplicação principal.
# Isso significa que todos os endpoints definidos no arquivo 'leitor.py'
# agora fazem parte desta API.
app.include_router(leitores_router)
# Conecta as rotas de livros na aplicação principal.
app.include_router(livros_router)