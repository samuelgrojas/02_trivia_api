import os
from flask import Flask, request, abort, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import random

from models import setup_db, Question, Category

QUESTIONS_PER_PAGE = 10

def create_app(test_config=None, database_path=None):
  # create and configure the app
  app = Flask(__name__)
  setup_db(app, database_path)

  CORS(app, resources={r"/*": {"origins": "*"}})

  @app.after_request
  def after_request(response):
      response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
      response.headers.add('Access-Control-Allow-Methods', 'GET,POST,DELETE,OPTIONS')
      return response

  @app.route('/categories', methods=['GET'])
  def get_categories():
      categories = Category.query.order_by(Category.id).all()
      if len(categories) == 0:
          abort(404)

      categories_dict = {category.id: category.type for category in categories}

      return jsonify({
          'success': True,
          'categories': categories_dict
      })

  @app.route('/questions', methods=['GET'])
  def get_questions():
      page = request.args.get('page', 1, type=int)
      start = (page - 1) * QUESTIONS_PER_PAGE
      end = start + QUESTIONS_PER_PAGE

      questions = Question.query.order_by(Question.id).all()
      formatted_questions = [question.format() for question in questions]
      current_questions = formatted_questions[start:end]

      if len(current_questions) == 0:
          abort(404)

      categories = Category.query.order_by(Category.id).all()
      categories_dict = {category.id: category.type for category in categories}

      return jsonify({
          'success': True,
          'questions': current_questions,
          'total_questions': len(formatted_questions),
          'categories': categories_dict,
          'current_category': None
      })

  @app.route('/questions/<int:question_id>', methods=['DELETE'])
  def delete_question(question_id):
      question = Question.query.get(question_id)
      if question is None:
          abort(404)

      try:
          question.delete()
          return jsonify({
              'success': True,
              'deleted': question_id
          })
      except:
          abort(422)

  @app.route('/questions', methods=['POST'])
  def handle_questions():
      data = request.get_json()

      # Si el cuerpo contiene 'searchTerm', ejecutamos búsqueda
      if 'searchTerm' in data:
          search_term = data.get('searchTerm', '')
          questions = Question.query.filter(Question.question.ilike(f'%{search_term}%')).all()
          formatted_questions = [question.format() for question in questions]

          return jsonify({
              'success': True,
              'questions': formatted_questions,
              'total_questions': len(formatted_questions),
              'current_category': None
          })

      # Si no contiene 'searchTerm', asumimos que es una creación de pregunta
      new_question = data.get('question', None)
      new_answer = data.get('answer', None)
      new_category = data.get('category', None)
      new_difficulty = data.get('difficulty', None)

      if not (new_question and new_answer and new_category and new_difficulty):
          abort(400)

      try:
          question = Question(
              question=new_question,
              answer=new_answer,
              category=new_category,
              difficulty=new_difficulty
          )
          question.insert()

          return jsonify({
              'success': True,
              'created': question.id
          })
      except:
          abort(422)

  @app.route('/categories/<int:category_id>/questions', methods=['GET'])
  def get_questions_by_category(category_id):
      category = Category.query.get(category_id)
      if category is None:
          abort(404)
      questions = Question.query.filter(Question.category == str(category_id)).all()
      formatted_questions = [question.format() for question in questions]

      return jsonify({
          'success': True,
          'questions': formatted_questions,
          'total_questions': len(formatted_questions),
          'current_category': category.type
      })


  @app.route('/quizzes', methods=['POST'])
  def play_quiz():
      data = request.get_json()

      previous_questions = data.get('previous_questions', [])
      quiz_category = data.get('quiz_category', None)

      if quiz_category is None:
          abort(400)

      if quiz_category['id'] == 0:
          questions_query = Question.query
      else:
          questions_query = Question.query.filter(Question.category == str(quiz_category['id']))

      questions = questions_query.filter(Question.id.notin_(previous_questions)).all()
      formatted_questions = [question.format() for question in questions]

      if len(formatted_questions) == 0:
          return jsonify({
              'success': True,
              'question': None
          })

      random_question = random.choice(formatted_questions)

      return jsonify({
          'success': True,
          'question': random_question
      })

  @app.errorhandler(400)
  def bad_request(error):
      return jsonify({
          'success': False,
          'error': 400,
          'message': 'Bad request'
      }), 400
  
  @app.errorhandler(404)
  def not_found(error):
      return jsonify({
          'success': False,
          'error': 404,
          'message': 'resource not found'
      }), 404

  @app.errorhandler(422)
  def unprocessable(error):
      return jsonify({
          'success': False,
          'error': 422,
          'message': 'Unprocessable entity'
      }), 422
  
  @app.errorhandler(500)
  def internal_error(error):
        return jsonify({
            'success': False,
            'error': 500,
            'message': 'Internal server error'
        }), 500

  return app

    