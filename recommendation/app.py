from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import os
from datetime import datetime

app = Flask(__name__, 
            template_folder='..',
            static_folder='../static')
app.secret_key = 'your-secret-key-change-this-in-production'
CORS(app)

# Import custom modules
from career_data import get_all_careers, get_career_by_id, CAREER_DATABASE
from recommendation_engine import CareerRecommendationEngine

# Initialize recommendation engine
recommendation_engine = CareerRecommendationEngine()

# ============================================
# Routes - Landing and Dashboard
# ============================================

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@app.route('/index.html')
def index_html():
    """Landing page (alternate URL)"""
    return render_template('index.html')

@app.route('/register.html')
def register():
    """Registration page"""
    return render_template('register.html')

@app.route('/dashboard.html')
def dashboard():
    """User dashboard"""
    return render_template('dashboard.html')

@app.route('/career_quiz.html')
def career_quiz():
    """Career quiz page"""
    return render_template('career_quiz.html')

@app.route('/recommendations.html')
def recommendations():
    """Recommendations page"""
    return render_template('recommendations.html')

@app.route('/aptitude_test.html')
def aptitude_test():
    """Aptitude test page"""
    return render_template('aptitude_test.html')

@app.route('/trivia.html')
def trivia():
    """Trivia quiz page"""
    return render_template('trivia.html')

@app.route('/career_profile.html')
def career_profile():
    """Career profile page"""
    return render_template('career_profile.html')

# ============================================
# API Routes - Career Recommendations
# ============================================

@app.route('/api/careers', methods=['GET'])
def get_careers():
    """Get all available careers"""
    try:
        careers = get_all_careers()
        return jsonify({
            'success': True,
            'careers': careers,
            'count': len(careers)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/career/<int:career_id>', methods=['GET'])
def get_career(career_id):
    """Get specific career details"""
    try:
        career = get_career_by_id(career_id)
        if career:
            return jsonify({
                'success': True,
                'career': career
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Career not found'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/recommend', methods=['POST'])
def get_recommendations():
    """
    Get personalized career recommendations based on user input
    
    Expected JSON payload:
    {
        "interests": ["technology", "problem solving", "creativity"],
        "skills": ["programming", "mathematics", "communication"],
        "education_level": "high school",
        "preferred_work_environment": "office",
        "salary_expectation": "high",
        "personality_type": "analytical"
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        # Extract user preferences
        interests = data.get('interests', [])
        skills = data.get('skills', [])
        education_level = data.get('education_level', '')
        work_environment = data.get('preferred_work_environment', '')
        salary_expectation = data.get('salary_expectation', '')
        personality_type = data.get('personality_type', '')
        
        # Get recommendations from the engine
        recommendations = recommendation_engine.get_recommendations(
            interests=interests,
            skills=skills,
            education_level=education_level,
            work_environment=work_environment,
            salary_expectation=salary_expectation,
            personality_type=personality_type
        )
        
        # Store recommendations in session
        if 'user' in session:
            session['last_recommendations'] = recommendations
            session['recommendation_date'] = datetime.now().isoformat()
        
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'count': len(recommendations)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/quiz/submit', methods=['POST'])
def submit_quiz():
    """
    Process career quiz responses and generate recommendations
    
    Expected JSON payload:
    {
        "user_id": "optional",
        "answers": {
            "q1": "answer1",
            "q2": "answer2",
            ...
        }
    }
    """
    try:
        data = request.get_json()
        answers = data.get('answers', {})
        
        # Process quiz answers to extract interests and skills
        interests, skills = recommendation_engine.process_quiz_answers(answers)
        
        # Generate recommendations
        recommendations = recommendation_engine.get_recommendations(
            interests=interests,
            skills=skills
        )
        
        return jsonify({
            'success': True,
            'interests': interests,
            'skills': skills,
            'recommendations': recommendations
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# API Routes - Search and Filter
# ============================================

@app.route('/api/search', methods=['GET'])
def search_careers():
    """Search careers by keyword"""
    try:
        query = request.args.get('q', '').lower()
        
        if not query:
            return jsonify({
                'success': False,
                'error': 'Search query required'
            }), 400
        
        # Search through careers
        results = []
        for career in CAREER_DATABASE:
            if (query in career['name'].lower() or 
                query in career['description'].lower() or
                any(query in skill.lower() for skill in career['required_skills'])):
                results.append(career)
        
        return jsonify({
            'success': True,
            'results': results,
            'count': len(results)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/filter', methods=['POST'])
def filter_careers():
    """Filter careers by various criteria"""
    try:
        data = request.get_json()
        
        category = data.get('category')
        min_salary = data.get('min_salary', 0)
        max_salary = data.get('max_salary', float('inf'))
        education = data.get('education_level')
        
        filtered_careers = []
        
        for career in CAREER_DATABASE:
            # Apply filters
            if category and career['category'] != category:
                continue
            
            if career['salary_range']['min'] < min_salary:
                continue
            
            if career['salary_range']['max'] > max_salary:
                continue
            
            if education and career['education_required'] != education:
                continue
            
            filtered_careers.append(career)
        
        return jsonify({
            'success': True,
            'careers': filtered_careers,
            'count': len(filtered_careers)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# API Routes - User Session
# ============================================

@app.route('/api/login', methods=['POST'])
def login():
    """Simple login (integrate with auth server)"""
    try:
        data = request.get_json()
        username = data.get('username')
        
        # Simple session creation (enhance with actual auth)
        session['user'] = {
            'username': username,
            'login_time': datetime.now().isoformat()
        }
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'user': session['user']
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.pop('user', None)
    return jsonify({
        'success': True,
        'message': 'Logout successful'
    })

# ============================================
# API Routes - Statistics and Insights
# ============================================

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Get career statistics and insights"""
    try:
        # Calculate statistics
        total_careers = len(CAREER_DATABASE)
        categories = list(set(career['category'] for career in CAREER_DATABASE))
        
        avg_salary = np.mean([
            (career['salary_range']['min'] + career['salary_range']['max']) / 2
            for career in CAREER_DATABASE
        ])
        
        category_distribution = {}
        for career in CAREER_DATABASE:
            cat = career['category']
            category_distribution[cat] = category_distribution.get(cat, 0) + 1
        
        return jsonify({
            'success': True,
            'statistics': {
                'total_careers': total_careers,
                'categories': categories,
                'category_count': len(categories),
                'average_salary': round(avg_salary, 2),
                'category_distribution': category_distribution
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ============================================
# Error Handlers
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

# ============================================
# Main Application Entry Point
# ============================================

if __name__ == '__main__':
    print("=" * 50)
    print("Personal Career Navigator - Recommendation Server")
    print("=" * 50)
    print("Starting Flask server...")
    print("Server running on: http://localhost:5000")
    print("=" * 50)
    
    # Run the Flask app
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
