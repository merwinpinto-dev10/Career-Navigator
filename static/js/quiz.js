/**
 * Quiz JavaScript
 * Handles quiz logic, question rendering, and answer processing
 */

// ============================================
// Quiz Manager Class
// ============================================
class QuizManager {
    constructor(questions) {
        this.questions = questions;
        this.currentQuestionIndex = 0;
        this.answers = {};
        this.startTime = Date.now();
    }

    /**
     * Get current question
     */
    getCurrentQuestion() {
        return this.questions[this.currentQuestionIndex];
    }

    /**
     * Check if there's a next question
     */
    hasNextQuestion() {
        return this.currentQuestionIndex < this.questions.length - 1;
    }

    /**
     * Move to next question
     */
    nextQuestion() {
        if (this.hasNextQuestion()) {
            this.currentQuestionIndex++;
            return true;
        }
        return false;
    }

    /**
     * Move to previous question
     */
    previousQuestion() {
        if (this.currentQuestionIndex > 0) {
            this.currentQuestionIndex--;
            return true;
        }
        return false;
    }

    /**
     * Save answer for current question
     */
    saveAnswer(questionId, answer) {
        this.answers[questionId] = answer;
    }

    /**
     * Get answer for question
     */
    getAnswer(questionId) {
        return this.answers[questionId];
    }

    /**
     * Check if current question is answered
     */
    isCurrentQuestionAnswered() {
        const question = this.getCurrentQuestion();
        return this.answers[question.id] !== undefined;
    }

    /**
     * Get progress percentage
     */
    getProgress() {
        return ((this.currentQuestionIndex + 1) / this.questions.length) * 100;
    }

    /**
     * Get elapsed time in seconds
     */
    getElapsedTime() {
        return Math.floor((Date.now() - this.startTime) / 1000);
    }

    /**
     * Get all answers
     */
    getAllAnswers() {
        return { ...this.answers };
    }

    /**
     * Calculate score (for tests with correct answers)
     */
    calculateScore(correctAnswers) {
        let score = 0;
        Object.keys(this.answers).forEach(questionId => {
            if (correctAnswers[questionId] === this.answers[questionId]) {
                score++;
            }
        });
        return score;
    }

    /**
     * Reset quiz
     */
    reset() {
        this.currentQuestionIndex = 0;
        this.answers = {};
        this.startTime = Date.now();
    }
}

// ============================================
// Question Renderer
// ============================================
class QuestionRenderer {
    /**
     * Render multiple choice question
     */
    static renderMultipleChoice(question, selectedAnswer = null) {
        const options = question.options.map(option => `
            <label class="option-label">
                <input 
                    type="radio" 
                    name="${question.id}" 
                    value="${option.value}"
                    ${selectedAnswer === option.value ? 'checked' : ''}
                >
                <span class="option-text">${option.label}</span>
            </label>
        `).join('');

        return `
            <div class="question-card">
                <h2 class="question-title">${question.question}</h2>
                <div class="options-container">
                    ${options}
                </div>
            </div>
        `;
    }

    /**
     * Render text input question
     */
    static renderTextInput(question, savedAnswer = '') {
        return `
            <div class="question-card">
                <h2 class="question-title">${question.question}</h2>
                <div class="answer-input">
                    <input 
                        type="text" 
                        id="answer-${question.id}" 
                        class="input-field"
                        placeholder="Enter your answer"
                        value="${savedAnswer}"
                    >
                </div>
            </div>
        `;
    }

    /**
     * Render number input question
     */
    static renderNumberInput(question, savedAnswer = '') {
        return `
            <div class="question-card">
                <h2 class="question-title">${question.question}</h2>
                <div class="answer-input">
                    <input 
                        type="number" 
                        id="answer-${question.id}" 
                        class="input-field"
                        placeholder="Enter your answer"
                        value="${savedAnswer}"
                        step="any"
                    >
                </div>
            </div>
        `;
    }

    /**
     * Render question based on type
     */
    static render(question, savedAnswer = null) {
        switch (question.type) {
            case 'multiple-choice':
                return this.renderMultipleChoice(question, savedAnswer);
            case 'text':
                return this.renderTextInput(question, savedAnswer);
            case 'number':
                return this.renderNumberInput(question, savedAnswer);
            default:
                return this.renderMultipleChoice(question, savedAnswer);
        }
    }
}

// ============================================
// Timer Class
// ============================================
class Timer {
    constructor(durationSeconds, onTick, onComplete) {
        this.duration = durationSeconds;
        this.remaining = durationSeconds;
        this.onTick = onTick;
        this.onComplete = onComplete;
        this.intervalId = null;
    }

    /**
     * Start the timer
     */
    start() {
        this.intervalId = setInterval(() => {
            this.remaining--;

            if (this.onTick) {
                this.onTick(this.remaining);
            }

            if (this.remaining <= 0) {
                this.stop();
                if (this.onComplete) {
                    this.onComplete();
                }
            }
        }, 1000);
    }

    /**
     * Stop the timer
     */
    stop() {
        if (this.intervalId) {
            clearInterval(this.intervalId);
            this.intervalId = null;
        }
    }

    /**
     * Pause the timer
     */
    pause() {
        this.stop();
    }

    /**
     * Resume the timer
     */
    resume() {
        if (!this.intervalId) {
            this.start();
        }
    }

    /**
     * Reset the timer
     */
    reset() {
        this.stop();
        this.remaining = this.duration;
    }

    /**
     * Format time as MM:SS
     */
    static formatTime(seconds) {
        const minutes = Math.floor(seconds / 60);
        const secs = seconds % 60;
        return `${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }
}

// ============================================
// Quiz Analytics
// ============================================
class QuizAnalytics {
    /**
     * Extract interests from answers
     */
    static extractInterests(answers) {
        const interests = new Set();
        const interestMap = {
            'technology': ['coding', 'computers', 'programming', 'software', 'tech'],
            'healthcare': ['medical', 'health', 'patient', 'medicine', 'care'],
            'business': ['management', 'business', 'leadership', 'finance', 'marketing'],
            'creativity': ['art', 'design', 'creative', 'drawing', 'music'],
            'science': ['science', 'research', 'experiment', 'discovery'],
            'helping others': ['help', 'support', 'assist', 'teach'],
            'problem solving': ['solve', 'puzzle', 'challenge', 'logic']
        };

        const answerText = Object.values(answers).join(' ').toLowerCase();

        Object.entries(interestMap).forEach(([interest, keywords]) => {
            if (keywords.some(keyword => answerText.includes(keyword))) {
                interests.add(interest);
            }
        });

        return Array.from(interests);
    }

    /**
     * Extract skills from answers
     */
    static extractSkills(answers) {
        const skills = new Set();
        const skillMap = {
            'communication': ['speaking', 'writing', 'presenting', 'communication'],
            'mathematics': ['math', 'numbers', 'calculations', 'statistics'],
            'creativity': ['creative', 'innovative', 'artistic'],
            'analytical thinking': ['analysis', 'data', 'research', 'analytical'],
            'leadership': ['lead', 'manage', 'organize', 'coordinate']
        };

        const answerText = Object.values(answers).join(' ').toLowerCase();

        Object.entries(skillMap).forEach(([skill, keywords]) => {
            if (keywords.some(keyword => answerText.includes(keyword))) {
                skills.add(skill);
            }
        });

        return Array.from(skills);
    }

    /**
     * Generate quiz summary
     */
    static generateSummary(answers, elapsedTime) {
        return {
            totalQuestions: Object.keys(answers).length,
            interests: this.extractInterests(answers),
            skills: this.extractSkills(answers),
            timeSpent: elapsedTime,
            completionRate: 100
        };
    }
}

// ============================================
// Export for use in HTML files
// ============================================
if (typeof window !== 'undefined') {
    window.QuizManager = QuizManager;
    window.QuestionRenderer = QuestionRenderer;
    window.Timer = Timer;
    window.QuizAnalytics = QuizAnalytics;
}
