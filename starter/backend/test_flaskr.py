import os
import unittest
import json
from flask_sqlalchemy import SQLAlchemy

from flaskr import create_app
from models import Question, Category
class TriviaTestCase(unittest.TestCase):
    """This class represents the trivia test case"""

    def setUp(self):
        self.database_name = "trivia_test"
        self.database_path = "postgresql://postgres:1234@localhost:5432/{}".format(self.database_name)
        self.app = create_app(database_path=self.database_path)
        self.client = self.app.test_client

    def tearDown(self):
        pass

    # GET /categories
    def test_get_categories_success(self):
        res = self.client().get('/categories')
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['categories'])

    def test_get_categories_failure(self):
        res = self.client().get('/categories/9999')
        self.assertEqual(res.status_code, 404)

    # GET /questions
    def test_get_questions_success(self):
        res = self.client().get('/questions')
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['questions'])

    def test_get_questions_failure(self):
        res = self.client().get('/questions?page=9999')
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 404)

    # POST /questions (create)
    def test_create_question_success(self):
        new_question = {
            "question": "¿Cuál es la capital de España?",
            "answer": "Madrid",
            "category": "3",
            "difficulty": 2
        }
        res = self.client().post('/questions', json=new_question)
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['created'])

    def test_create_question_failure(self):
        incomplete_question = {
            "question": "¿Falta algo?"
        }
        res = self.client().post('/questions', json=incomplete_question)
        self.assertEqual(res.status_code, 400)

    # POST /questions (search)
    def test_search_question_success(self):
        res = self.client().post('/questions', json={"searchTerm": "capital"})
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(data['questions'])

    def test_search_question_failure(self):
        res = self.client().post('/questions', json={"searchTerm": "zzzzzzzz"})
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(data['questions']), 0)

    # DELETE /questions/<id>
    def test_delete_question_success(self):
        
        with self.app.app_context():
                question = Question(question="Test", answer="Test", category="1", difficulty=1)
                question.insert()
                question_id = question.id

        res = self.client().delete(f'/questions/{question_id}')
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(data['deleted'], question_id)

    def test_delete_question_failure(self):
        res = self.client().delete('/questions/9999')
        self.assertEqual(res.status_code, 404)

    # POST /quizzes
    def test_quiz_success(self):
        res = self.client().post('/quizzes', json={
            "previous_questions": [],
            "quiz_category": {"type": "Science", "id": "1"}
        })
        data = json.loads(res.data)
        self.assertEqual(res.status_code, 200)
        self.assertTrue('question' in data)

    def test_quiz_failure(self):
        res = self.client().post('/quizzes', json={})
        self.assertEqual(res.status_code, 400)

if __name__ == "__main__":
    unittest.main()