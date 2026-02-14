/**
 * Personal Career Navigator - Main JavaScript
 * Handles core functionality, API calls, and utilities
 */

// ============================================
// Configuration
// ============================================
const CONFIG = {
    API_BASE_URL: 'http://localhost:5000',
    AUTH_BASE_URL: 'http://localhost:5001',
    ENDPOINTS: {
        careers: '/api/careers',
        career: '/api/career',
        recommend: '/api/recommend',
        search: '/api/search',
        filter: '/api/filter',
        stats: '/api/stats',
        auth: {
            login: '/api/auth/login',
            register: '/api/auth/register',
            logout: '/api/auth/logout',
            check: '/api/auth/check'
        },
        user: {
            profile: '/api/user/profile',
            saveRecommendations: '/api/user/recommendations/save',
            saveQuiz: '/api/user/quiz/save'
        }
    }
};

// ============================================
// API Helper Functions
// ============================================
class API {
    /**
     * Make a GET request
     */
    static async get(url, options = {}) {
        try {
            const response = await fetch(url, {
                method: 'GET',
                credentials: 'include',
                ...options
            });
            return await response.json();
        } catch (error) {
            console.error('GET request failed:', error);
            throw error;
        }
    }

    /**
     * Make a POST request
     */
    static async post(url, data, options = {}) {
        try {
            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                credentials: 'include',
                body: JSON.stringify(data),
                ...options
            });
            return await response.json();
        } catch (error) {
            console.error('POST request failed:', error);
            throw error;
        }
    }

    /**
     * Make a PUT request
     */
    static async put(url, data, options = {}) {
        try {
            const response = await fetch(url, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                credentials: 'include',
                body: JSON.stringify(data),
                ...options
            });
            return await response.json();
        } catch (error) {
            console.error('PUT request failed:', error);
            throw error;
        }
    }
}

// ============================================
// Career Service
// ============================================
class CareerService {
    /**
     * Get all careers
     */
    static async getAllCareers() {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.careers}`;
        return await API.get(url);
    }

    /**
     * Get career by ID
     */
    static async getCareerById(id) {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.career}/${id}`;
        return await API.get(url);
    }

    /**
     * Get career recommendations
     */
    static async getRecommendations(userData) {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.recommend}`;
        return await API.post(url, userData);
    }

    /**
     * Search careers
     */
    static async searchCareers(query) {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.search}?q=${encodeURIComponent(query)}`;
        return await API.get(url);
    }

    /**
     * Filter careers
     */
    static async filterCareers(filters) {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.filter}`;
        return await API.post(url, filters);
    }

    /**
     * Get statistics
     */
    static async getStatistics() {
        const url = `${CONFIG.API_BASE_URL}${CONFIG.ENDPOINTS.stats}`;
        return await API.get(url);
    }
}

// ============================================
// Authentication Service
// ============================================
class AuthService {
    /**
     * Login user
     */
    static async login(username, password) {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.auth.login}`;
        const response = await API.post(url, { username, password });

        if (response.success) {
            this.saveUser(response.user);
        }

        return response;
    }

    /**
     * Register user
     */
    static async register(userData) {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.auth.register}`;
        const response = await API.post(url, userData);

        if (response.success) {
            this.saveUser(response.user);
        }

        return response;
    }

    /**
     * Logout user
     */
    static async logout() {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.auth.logout}`;
        await API.post(url, {});
        this.clearUser();
    }

    /**
     * Check authentication status
     */
    static async checkAuth() {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.auth.check}`;
        return await API.get(url);
    }

    /**
     * Save user to localStorage
     */
    static saveUser(user) {
        localStorage.setItem('user', JSON.stringify(user));
    }

    /**
     * Get user from localStorage
     */
    static getUser() {
        const userStr = localStorage.getItem('user');
        return userStr ? JSON.parse(userStr) : null;
    }

    /**
     * Clear user from localStorage
     */
    static clearUser() {
        localStorage.removeItem('user');
    }

    /**
     * Check if user is authenticated
     */
    static isAuthenticated() {
        return this.getUser() !== null;
    }
}

// ============================================
// User Service
// ============================================
class UserService {
    /**
     * Get user profile
     */
    static async getProfile() {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.user.profile}`;
        return await API.get(url);
    }

    /**
     * Update user profile
     */
    static async updateProfile(profileData) {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.user.profile}`;
        return await API.put(url, profileData);
    }

    /**
     * Save recommendations to user history
     */
    static async saveRecommendations(recommendations, userInput) {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.user.saveRecommendations}`;
        return await API.post(url, { recommendations, user_input: userInput });
    }

    /**
     * Save quiz results
     */
    static async saveQuizResults(quizData) {
        const url = `${CONFIG.AUTH_BASE_URL}${CONFIG.ENDPOINTS.user.saveQuiz}`;
        return await API.post(url, quizData);
    }
}

// ============================================
// Utility Functions
// ============================================
class Utils {
    /**
     * Format currency
     */
    static formatCurrency(amount, currency = 'USD') {
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: currency,
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        }).format(amount);
    }

    /**
     * Format number with commas
     */
    static formatNumber(number) {
        return number.toLocaleString('en-US');
    }

    /**
     * Debounce function
     */
    static debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    /**
     * Show notification
     */
    static showNotification(message, type = 'info') {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 1rem 1.5rem;
            background: white;
            border-radius: 0.5rem;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
            z-index: 9999;
            animation: slideInRight 0.3s ease-out;
        `;

        // Add to body
        document.body.appendChild(notification);

        // Remove after 3 seconds
        setTimeout(() => {
            notification.style.animation = 'slideOutRight 0.3s ease-out';
            setTimeout(() => {
                document.body.removeChild(notification);
            }, 300);
        }, 3000);
    }

    /**
     * Show loading spinner
     */
    static showLoading(element) {
        element.innerHTML = `
            <div class="loading-state">
                <div class="loader"></div>
                <p>Loading...</p>
            </div>
        `;
    }

    /**
     * Show error message
     */
    static showError(element, message) {
        element.innerHTML = `
            <div class="error-state">
                <div class="error-icon">⚠️</div>
                <h3>Error</h3>
                <p>${message}</p>
            </div>
        `;
    }

    /**
     * Validate email
     */
    static isValidEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    }

    /**
     * Get URL parameter
     */
    static getUrlParameter(name) {
        const urlParams = new URLSearchParams(window.location.search);
        return urlParams.get(name);
    }

    /**
     * Scroll to top smoothly
     */
    static scrollToTop() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    }

    /**
     * Copy to clipboard
     */
    static async copyToClipboard(text) {
        try {
            await navigator.clipboard.writeText(text);
            this.showNotification('Copied to clipboard!', 'success');
        } catch (err) {
            console.error('Failed to copy:', err);
            this.showNotification('Failed to copy', 'error');
        }
    }
}

// ============================================
// Local Storage Helper
// ============================================
class Storage {
    /**
     * Save to localStorage
     */
    static save(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
            return true;
        } catch (error) {
            console.error('Error saving to localStorage:', error);
            return false;
        }
    }

    /**
     * Get from localStorage
     */
    static get(key) {
        try {
            const item = localStorage.getItem(key);
            return item ? JSON.parse(item) : null;
        } catch (error) {
            console.error('Error reading from localStorage:', error);
            return null;
        }
    }

    /**
     * Remove from localStorage
     */
    static remove(key) {
        try {
            localStorage.removeItem(key);
            return true;
        } catch (error) {
            console.error('Error removing from localStorage:', error);
            return false;
        }
    }

    /**
     * Clear all localStorage
     */
    static clear() {
        try {
            localStorage.clear();
            return true;
        } catch (error) {
            console.error('Error clearing localStorage:', error);
            return false;
        }
    }
}

// ============================================
// Page Protection (Require Auth)
// ============================================
function requireAuth() {
    if (!AuthService.isAuthenticated()) {
        window.location.href = 'index.html';
        return false;
    }
    return true;
}

// ============================================
// Initialize App
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    console.log('Personal Career Navigator - App Initialized');

    // Add animations to elements
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, {
        threshold: 0.1
    });

    // Observe elements with animation class
    document.querySelectorAll('.animate-on-scroll').forEach((el) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
        observer.observe(el);
    });
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        API,
        CareerService,
        AuthService,
        UserService,
        Utils,
        Storage,
        requireAuth
    };
}
