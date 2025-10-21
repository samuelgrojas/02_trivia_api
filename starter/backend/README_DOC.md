## API Endpoints Documentation  
Esta sección describe detalladamente los endpoints disponibles en la API del proyecto Trivia App.

---

# GET /categories

- **Descripción**: Obtiene todas las categorías disponibles.
- **Request Parameters**: Ninguno.
- **Response Body**:
```
{
  "success": true,
  "categories": {
    "1": "Science",
    "2": "Art",
    "3": "Geography",
    "4": "History",
    "5": "Entertainment",
    "6": "Sports"
  }
}
```

---

# GET /questions?page=<int>

- **Descripción**: Obtiene una lista paginada de preguntas.
- **Request Parameters**:  
  - `page` (opcional): número de página (por defecto: 1).
- **Response Body**:
```
{
  "success": true,
  "questions": [
    {
      "id": 1,
      "question": "¿Cuál es la capital de Francia?",
      "answer": "París",
      "category": "3",
      "difficulty": 2
    },
    ...
  ],
  "total_questions": 50,
  "categories": {
    "1": "Science",
    "2": "Art",
    "3": "Geography",
    "4": "History",
    "5": "Entertainment",
    "6": "Sports"
  },
  "current_category": null
}
```

---

# DELETE /questions/<int:question_id>

- **Descripción**: Elimina una pregunta por su ID.
- **Request Parameters**: Ninguno.
- **Response Body**:
```
{
  "success": true,
  "deleted": 5
}
```

---

# POST /questions

- **Descripción**: Crea una nueva pregunta.
- **Request Body**:
```
{
  "question": "¿Cuál es la capital de Francia?",
  "answer": "París",
  "category": "3",
  "difficulty": 2
}
```
- **Response Body**:
```
{
  "success": true,
  "created": 23
}
```

---

# POST /questions/search

- **Descripción**: Busca preguntas que contengan el término dado.
- **Request Body**:
```
{
  "searchTerm": "capital"
}
```
- **Response Body**:
```
{
  "success": true,
  "questions": [
    {
      "id": 1,
      "question": "¿Cuál es la capital de Francia?",
      "answer": "París",
      "category": "3",
      "difficulty": 2
    }
  ],
  "total_questions": 1,
  "current_category": null
}
```

---

# GET /categories/<int:category_id>/questions

- **Descripción**: Obtiene preguntas filtradas por categoría.
- **Request Parameters**: Ninguno.
- **Response Body**:
```
{
  "success": true,
  "questions": [
    {
      "id": 3,
      "question": "¿Cuál es el río más largo del mundo?",
      "answer": "Amazonas",
      "category": "3",
      "difficulty": 3
    }
  ],
  "total_questions": 1,
  "current_category": "Geography"
}
```

---

# POST /quizzes

- **Descripción**: Devuelve una pregunta aleatoria para el quiz, excluyendo las ya respondidas.
- **Request Body**:
```
{
  "previous_questions": [1, 4, 20],
  "quiz_category": {
    "type": "Science",
    "id": "1"
  }
}
```
- **Response Body**:
```
{
  "success": true,
  "question": {
    "id": 5,
    "question": "¿Qué planeta es conocido como el planeta rojo?",
    "answer": "Marte",
    "category": "1",
    "difficulty": 2
  }
}
```
