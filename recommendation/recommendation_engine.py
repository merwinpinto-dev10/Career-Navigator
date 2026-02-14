"""
Career Recommendation Engine
Machine Learning-based recommendation system for personalized career suggestions
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from career_data import CAREER_DATABASE, get_all_careers
import re

class CareerRecommendationEngine:
    """
    AI-powered career recommendation engine using content-based filtering
    and similarity scoring algorithms
    """
    
    def __init__(self):
        """Initialize the recommendation engine"""
        self.careers = get_all_careers()
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self._prepare_career_vectors()
    
    def _prepare_career_vectors(self):
        """Prepare TF-IDF vectors for all careers"""
        # Create text representations of each career
        career_texts = []
        for career in self.careers:
            # Combine relevant fields into a single text
            text = f"{career['name']} {career['description']} "
            text += " ".join(career['required_skills']) + " "
            text += " ".join(career['interests']) + " "
            text += f"{career['category']} {career['education_required']}"
            career_texts.append(text)
        
        # Create TF-IDF matrix
        self.career_vectors = self.vectorizer.fit_transform(career_texts)
    
    def get_recommendations(self, interests=None, skills=None, education_level=None,
                          work_environment=None, salary_expectation=None, 
                          personality_type=None, top_n=5):
        """
        Generate personalized career recommendations based on user profile
        
        Args:
            interests (list): User's interests
            skills (list): User's skills
            education_level (str): User's education level
            work_environment (str): Preferred work environment
            salary_expectation (str): Expected salary range (low/medium/high)
            personality_type (str): User's personality type
            top_n (int): Number of recommendations to return
            
        Returns:
            list: Top N recommended careers with match scores
        """
        
        # Create user profile text
        user_text = self._create_user_profile_text(
            interests, skills, education_level, 
            work_environment, personality_type
        )
        
        # Transform user profile to vector
        user_vector = self.vectorizer.transform([user_text])
        
        # Calculate similarity scores
        similarity_scores = cosine_similarity(user_vector, self.career_vectors)[0]
        
        # Apply additional filters and boost scores
        adjusted_scores = self._apply_filters_and_boosts(
            similarity_scores, education_level, 
            work_environment, salary_expectation, personality_type
        )
        
        # Get top N careers
        top_indices = np.argsort(adjusted_scores)[::-1][:top_n]
        
        # Prepare recommendations with scores
        recommendations = []
        for idx in top_indices:
            career = self.careers[idx].copy()
            career['match_score'] = round(float(adjusted_scores[idx] * 100), 2)
            career['match_reasons'] = self._get_match_reasons(
                career, interests, skills, personality_type
            )
            recommendations.append(career)
        
        return recommendations
    
    def _create_user_profile_text(self, interests, skills, education_level, 
                                   work_environment, personality_type):
        """Create a text representation of user profile"""
        text_parts = []
        
        if interests:
            text_parts.append(" ".join(interests))
        
        if skills:
            text_parts.append(" ".join(skills))
        
        if education_level:
            text_parts.append(education_level)
        
        if work_environment:
            text_parts.append(work_environment)
        
        if personality_type:
            text_parts.append(personality_type)
        
        return " ".join(text_parts)
    
    def _apply_filters_and_boosts(self, scores, education_level, 
                                   work_environment, salary_expectation, 
                                   personality_type):
        """Apply filters and boost scores based on specific criteria"""
        adjusted_scores = scores.copy()
        
        for idx, career in enumerate(self.careers):
            # Education level boost
            if education_level:
                if self._education_matches(career['education_required'], education_level):
                    adjusted_scores[idx] *= 1.2
                else:
                    adjusted_scores[idx] *= 0.7
            
            # Work environment match
            if work_environment and career['work_environment'] == work_environment:
                adjusted_scores[idx] *= 1.15
            
            # Salary expectation boost
            if salary_expectation:
                if self._salary_matches(career['salary_range'], salary_expectation):
                    adjusted_scores[idx] *= 1.1
            
            # Personality type match
            if personality_type:
                if personality_type.lower() in [p.lower() for p in career['personality_fit']]:
                    adjusted_scores[idx] *= 1.25
        
        return adjusted_scores
    
    def _education_matches(self, required_education, user_education):
        """Check if education level matches"""
        education_hierarchy = {
            'high school': 1,
            'associate degree': 2,
            'bachelor\'s degree': 3,
            'bachelor\'s degree or portfolio': 3,
            'bachelor\'s or master\'s degree': 4,
            'master\'s degree': 4,
            'doctoral degree': 5
        }
        
        required_level = education_hierarchy.get(required_education.lower(), 3)
        user_level = education_hierarchy.get(user_education.lower(), 3)
        
        # User should have at least the required education
        return user_level >= required_level
    
    def _salary_matches(self, salary_range, expectation):
        """Check if salary matches expectation"""
        avg_salary = (salary_range['min'] + salary_range['max']) / 2
        
        if expectation.lower() == 'low':
            return True  # All salaries are acceptable
        elif expectation.lower() == 'medium':
            return avg_salary >= 50000
        elif expectation.lower() == 'high':
            return avg_salary >= 80000
        
        return True
    
    def _get_match_reasons(self, career, interests, skills, personality_type):
        """Generate reasons why this career matches the user"""
        reasons = []
        
        # Check interest matches
        if interests:
            matching_interests = [i for i in interests 
                                if i.lower() in [ci.lower() for ci in career['interests']]]
            if matching_interests:
                reasons.append(f"Matches your interest in {', '.join(matching_interests[:2])}")
        
        # Check skill matches
        if skills:
            matching_skills = [s for s in skills 
                             if s.lower() in [cs.lower() for cs in career['required_skills']]]
            if matching_skills:
                reasons.append(f"Utilizes your skills in {', '.join(matching_skills[:2])}")
        
        # Check personality match
        if personality_type:
            if personality_type.lower() in [p.lower() for p in career['personality_fit']]:
                reasons.append(f"Fits your {personality_type} personality")
        
        # Job outlook
        if career.get('job_outlook') == 'Excellent':
            reasons.append("Excellent job outlook and growth potential")
        
        return reasons if reasons else ["Based on your overall profile"]
    
    def process_quiz_answers(self, answers):
        """
        Process quiz answers to extract interests and skills
        
        Args:
            answers (dict): Dictionary of question IDs and answers
            
        Returns:
            tuple: (interests, skills)
        """
        interests = []
        skills = []
        
        # Interest mapping based on common quiz patterns
        interest_keywords = {
            'technology': ['coding', 'computers', 'programming', 'software', 'tech'],
            'healthcare': ['medical', 'health', 'patient', 'medicine', 'care'],
            'business': ['management', 'business', 'leadership', 'finance', 'marketing'],
            'creativity': ['art', 'design', 'creative', 'drawing', 'music'],
            'science': ['science', 'research', 'experiment', 'discovery', 'analysis'],
            'helping others': ['help', 'support', 'assist', 'teach', 'volunteer'],
            'problem solving': ['solve', 'puzzle', 'challenge', 'logic', 'strategy']
        }
        
        # Skill mapping
        skill_keywords = {
            'communication': ['speaking', 'writing', 'presenting', 'communication'],
            'mathematics': ['math', 'numbers', 'calculations', 'statistics'],
            'creativity': ['creative', 'innovative', 'artistic', 'imaginative'],
            'analytical thinking': ['analysis', 'data', 'research', 'analytical'],
            'leadership': ['lead', 'manage', 'organize', 'coordinate'],
            'technical': ['technical', 'engineering', 'mechanics', 'building']
        }
        
        # Process answers
        answer_text = " ".join(str(v).lower() for v in answers.values())
        
        # Extract interests
        for interest, keywords in interest_keywords.items():
            if any(keyword in answer_text for keyword in keywords):
                interests.append(interest)
        
        # Extract skills
        for skill, keywords in skill_keywords.items():
            if any(keyword in answer_text for keyword in keywords):
                skills.append(skill)
        
        # Ensure we have at least some results
        if not interests:
            interests = ['problem solving', 'learning']
        
        if not skills:
            skills = ['communication', 'teamwork']
        
        return interests, skills
    
    def get_similar_careers(self, career_id, top_n=3):
        """
        Find careers similar to a given career
        
        Args:
            career_id (int): ID of the reference career
            top_n (int): Number of similar careers to return
            
        Returns:
            list: Similar careers
        """
        # Find the index of the career
        career_idx = None
        for idx, career in enumerate(self.careers):
            if career['id'] == career_id:
                career_idx = idx
                break
        
        if career_idx is None:
            return []
        
        # Get similarity scores for this career
        career_vector = self.career_vectors[career_idx]
        similarity_scores = cosine_similarity(career_vector, self.career_vectors)[0]
        
        # Exclude the career itself
        similarity_scores[career_idx] = -1
        
        # Get top N similar careers
        top_indices = np.argsort(similarity_scores)[::-1][:top_n]
        
        similar_careers = []
        for idx in top_indices:
            career = self.careers[idx].copy()
            career['similarity_score'] = round(float(similarity_scores[idx] * 100), 2)
            similar_careers.append(career)
        
        return similar_careers
