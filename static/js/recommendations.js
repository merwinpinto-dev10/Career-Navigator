/**
 * Recommendations JavaScript
 * Handles career recommendations display and interactions
 */

// ============================================
// Recommendations Manager
// ============================================
class RecommendationsManager {
    constructor() {
        this.recommendations = [];
        this.allCareers = [];
        this.filteredCareers = [];
    }

    /**
     * Load recommendations from API or storage
     */
    async loadRecommendations() {
        // Check localStorage first
        const stored = Storage.get('latestRecommendations');
        if (stored) {
            this.recommendations = stored;
            return this.recommendations;
        }

        // If no stored recommendations, return empty
        return [];
    }

    /**
     * Load all careers
     */
    async loadAllCareers() {
        try {
            const response = await CareerService.getAllCareers();
            if (response.success) {
                this.allCareers = response.careers;
                this.filteredCareers = response.careers;
                return this.allCareers;
            }
        } catch (error) {
            console.error('Error loading careers:', error);
            return [];
        }
    }

    /**
     * Filter careers by search term
     */
    filterBySearch(searchTerm) {
        const term = searchTerm.toLowerCase();
        this.filteredCareers = this.allCareers.filter(career =>
            career.name.toLowerCase().includes(term) ||
            career.description.toLowerCase().includes(term) ||
            career.category.toLowerCase().includes(term)
        );
        return this.filteredCareers;
    }

    /**
     * Filter careers by category
     */
    filterByCategory(category) {
        if (!category) {
            this.filteredCareers = this.allCareers;
        } else {
            this.filteredCareers = this.allCareers.filter(
                career => career.category === category
            );
        }
        return this.filteredCareers;
    }

    /**
     * Filter careers by multiple criteria
     */
    filterCareers(searchTerm = '', category = '') {
        let filtered = this.allCareers;

        // Apply search filter
        if (searchTerm) {
            const term = searchTerm.toLowerCase();
            filtered = filtered.filter(career =>
                career.name.toLowerCase().includes(term) ||
                career.description.toLowerCase().includes(term)
            );
        }

        // Apply category filter
        if (category) {
            filtered = filtered.filter(career => career.category === category);
        }

        this.filteredCareers = filtered;
        return this.filteredCareers;
    }

    /**
     * Get unique categories
     */
    getCategories() {
        return [...new Set(this.allCareers.map(career => career.category))];
    }

    /**
     * Sort careers by match score
     */
    sortByMatchScore(careers = this.recommendations) {
        return [...careers].sort((a, b) =>
            (b.match_score || 0) - (a.match_score || 0)
        );
    }

    /**
     * Sort careers by salary
     */
    sortBySalary(careers = this.filteredCareers, ascending = false) {
        return [...careers].sort((a, b) => {
            const avgA = (a.salary_range.min + a.salary_range.max) / 2;
            const avgB = (b.salary_range.min + b.salary_range.max) / 2;
            return ascending ? avgA - avgB : avgB - avgA;
        });
    }

    /**
     * Get career by ID
     */
    async getCareerById(id) {
        try {
            const response = await CareerService.getCareerById(id);
            if (response.success) {
                return response.career;
            }
        } catch (error) {
            console.error('Error loading career:', error);
            return null;
        }
    }
}

// ============================================
// Career Card Renderer
// ============================================
class CareerCardRenderer {
    /**
     * Render recommendation card with match score
     */
    static renderRecommendationCard(career) {
        return `
            <div class="recommendation-card">
                <div class="card-header">
                    <h3>${career.name}</h3>
                    <span class="match-badge">${career.match_score}% Match</span>
                </div>
                <p class="career-category">${career.category}</p>
                <p class="career-description">${career.description}</p>
                
                ${this.renderMatchReasons(career.match_reasons)}
                ${this.renderCareerDetails(career)}
                ${this.renderSkillsTags(career.required_skills)}
                
                <button onclick="viewCareerDetails(${career.id})" class="btn btn-outline btn-block">
                    View Full Profile
                </button>
            </div>
        `;
    }

    /**
     * Render match reasons
     */
    static renderMatchReasons(reasons) {
        if (!reasons || reasons.length === 0) return '';

        const reasonsList = reasons.map(reason => `<li>${reason}</li>`).join('');
        return `
            <div class="match-reasons">
                <h4>Why this matches you:</h4>
                <ul>${reasonsList}</ul>
            </div>
        `;
    }

    /**
     * Render career details
     */
    static renderCareerDetails(career) {
        return `
            <div class="career-details">
                <div class="detail-item">
                    <span class="detail-label">💰 Salary Range:</span>
                    <span class="detail-value">$${career.salary_range.min.toLocaleString()} - $${career.salary_range.max.toLocaleString()}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">🎓 Education:</span>
                    <span class="detail-value">${career.education_required}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">📈 Growth Rate:</span>
                    <span class="detail-value">${career.growth_rate}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">🎯 Job Outlook:</span>
                    <span class="detail-value">${career.job_outlook}</span>
                </div>
            </div>
        `;
    }

    /**
     * Render skills tags
     */
    static renderSkillsTags(skills) {
        const tags = skills.slice(0, 5).map(skill =>
            `<span class="skill-tag">${skill}</span>`
        ).join('');

        return `
            <div class="career-skills">
                <h4>Required Skills:</h4>
                <div class="skills-tags">${tags}</div>
            </div>
        `;
    }

    /**
     * Render simple career card
     */
    static renderCareerCard(career) {
        return `
            <div class="career-card">
                <h3>${career.name}</h3>
                <p class="career-category">${career.category}</p>
                <p class="career-description">${career.description.substring(0, 120)}...</p>
                <div class="career-salary">
                    💰 $${career.salary_range.min.toLocaleString()} - $${career.salary_range.max.toLocaleString()}
                </div>
                <button onclick="viewCareerDetails(${career.id})" class="btn btn-outline btn-sm">
                    Learn More
                </button>
            </div>
        `;
    }

    /**
     * Render empty state
     */
    static renderEmptyState(message = 'No recommendations yet') {
        return `
            <div class="empty-state">
                <div class="empty-icon">📝</div>
                <h3>${message}</h3>
                <p>Take the career quiz to get personalized recommendations based on your interests and skills.</p>
                <button onclick="window.location.href='career_quiz.html'" class="btn btn-primary">
                    Take Career Quiz
                </button>
            </div>
        `;
    }

    /**
     * Render loading state
     */
    static renderLoadingState() {
        return `
            <div class="loading-state">
                <div class="loader"></div>
                <p>Loading your personalized career recommendations...</p>
            </div>
        `;
    }
}

// ============================================
// Search and Filter Handler
// ============================================
class SearchFilterHandler {
    constructor(manager, onUpdate) {
        this.manager = manager;
        this.onUpdate = onUpdate;
        this.searchDebounce = null;
    }

    /**
     * Initialize event listeners
     */
    init() {
        const searchInput = document.getElementById('searchInput');
        const categoryFilter = document.getElementById('categoryFilter');

        if (searchInput) {
            searchInput.addEventListener('input', (e) => {
                this.handleSearch(e.target.value);
            });
        }

        if (categoryFilter) {
            categoryFilter.addEventListener('change', (e) => {
                this.handleCategoryChange(e.target.value);
            });
        }

        // Populate category options
        this.populateCategories();
    }

    /**
     * Handle search input with debounce
     */
    handleSearch(searchTerm) {
        clearTimeout(this.searchDebounce);
        this.searchDebounce = setTimeout(() => {
            const category = document.getElementById('categoryFilter')?.value || '';
            const filtered = this.manager.filterCareers(searchTerm, category);
            if (this.onUpdate) {
                this.onUpdate(filtered);
            }
        }, 300);
    }

    /**
     * Handle category filter change
     */
    handleCategoryChange(category) {
        const searchTerm = document.getElementById('searchInput')?.value || '';
        const filtered = this.manager.filterCareers(searchTerm, category);
        if (this.onUpdate) {
            this.onUpdate(filtered);
        }
    }

    /**
     * Populate category dropdown
     */
    populateCategories() {
        const categoryFilter = document.getElementById('categoryFilter');
        if (!categoryFilter) return;

        const categories = this.manager.getCategories();
        categories.forEach(category => {
            const option = document.createElement('option');
            option.value = category;
            option.textContent = category;
            categoryFilter.appendChild(option);
        });
    }
}

// ============================================
// Export for use in HTML files
// ============================================
if (typeof window !== 'undefined') {
    window.RecommendationsManager = RecommendationsManager;
    window.CareerCardRenderer = CareerCardRenderer;
    window.SearchFilterHandler = SearchFilterHandler;
}
