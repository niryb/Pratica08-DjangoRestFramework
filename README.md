# Prática Django REST – Biblioteca

Aplicação desenvolvida com **Django** e **Django Rest Framework (DRF)** para gerenciamento de **Autores** e **Editoras**, incluindo interface web e API REST.

---

## ▶️ Como rodar o projeto

O projeto utiliza **Docker**. Para subir a aplicação, execute na raiz do projeto:

```bash
docker compose up --build
```

Após a inicialização, a aplicação estará disponível em:

```
http://localhost:8000
```

---

## 🌐 Rota da aplicação web

* **Biblioteca (dashboard):**

```
http://localhost:8000/biblioteca/
```

---

## 🔌 Rotas da API REST

### 📌 Autor

* GET `/biblioteca/api/autores/` – Lista todos os autores
* POST `/biblioteca/api/autores/` – Cria um novo autor
* GET `/biblioteca/api/autores/{id}/` – Retorna um autor específico
* PUT `/biblioteca/api/autores/{id}/` – Atualiza um autor
* PATCH `/biblioteca/api/autores/{id}/` – Atualiza parcialmente um autor
* DELETE `/biblioteca/api/autores/{id}/` – Remove um autor

---

### 📌 Editora

* GET `/biblioteca/api/editoras/` – Lista todas as editoras
* POST `/biblioteca/api/editoras/` – Cria uma nova editora
* GET `/biblioteca/api/editoras/{id}/` – Retorna uma editora específica
* PUT `/biblioteca/api/editoras/{id}/` – Atualiza uma editora
* PATCH `/biblioteca/api/editoras/{id}/` – Atualiza parcialmente uma editora
* DELETE `/biblioteca/api/editoras/{id}/` – Remove uma editora

---

## ✅ Observação

A API segue o padrão REST e permite operações completas de CRUD utilizando os endpoints acima.
