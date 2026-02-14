"""
Career Data Module
Contains the career database with detailed information about various career paths
"""

CAREER_DATABASE = [
    {
        'id': 1,
        'name': 'Software Engineer',
        'category': 'Technology',
        'description': 'Design, develop, and maintain software applications and systems. Work with programming languages, frameworks, and cutting-edge technologies.',
        'detailed_description': 'Software engineers are the architects and builders of the digital world. They design, develop, test, and maintain software applications that power everything from mobile apps to enterprise systems. The role involves problem-solving, creative thinking, and continuous learning.',
        'required_skills': ['programming', 'problem solving', 'algorithms', 'data structures', 'teamwork', 'communication'],
        'interests': ['technology', 'problem solving', 'creativity', 'innovation', 'learning'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 70000, 'max': 150000, 'currency': 'USD'},
        'growth_rate': '22%',
        'work_environment': 'office',
        'personality_fit': ['analytical', 'creative', 'logical'],
        'job_outlook': 'Excellent',
        'related_careers': ['Data Scientist', 'Web Developer', 'DevOps Engineer']
    },
    {
        'id': 2,
        'name': 'Data Scientist',
        'category': 'Technology',
        'description': 'Analyze complex data sets to extract insights and drive business decisions using statistical analysis and machine learning.',
        'detailed_description': 'Data scientists combine statistics, programming, and domain expertise to extract meaningful insights from large datasets. They build predictive models, create data visualizations, and communicate findings to stakeholders.',
        'required_skills': ['statistics', 'machine learning', 'python', 'data analysis', 'visualization', 'communication'],
        'interests': ['mathematics', 'statistics', 'problem solving', 'research', 'technology'],
        'education_required': 'Bachelor\'s or Master\'s Degree',
        'salary_range': {'min': 85000, 'max': 165000, 'currency': 'USD'},
        'growth_rate': '31%',
        'work_environment': 'office',
        'personality_fit': ['analytical', 'detail-oriented', 'curious'],
        'job_outlook': 'Excellent',
        'related_careers': ['Machine Learning Engineer', 'Business Analyst', 'Research Scientist']
    },
    {
        'id': 3,
        'name': 'Graphic Designer',
        'category': 'Creative Arts',
        'description': 'Create visual concepts to communicate ideas that inspire, inform, and captivate consumers through digital and print media.',
        'detailed_description': 'Graphic designers blend art and technology to communicate ideas through images and layouts. They work on branding, advertising, web design, and various other visual media.',
        'required_skills': ['creativity', 'design software', 'visual communication', 'typography', 'color theory', 'attention to detail'],
        'interests': ['art', 'design', 'creativity', 'visual aesthetics', 'digital media'],
        'education_required': 'Bachelor\'s Degree or Portfolio',
        'salary_range': {'min': 45000, 'max': 85000, 'currency': 'USD'},
        'growth_rate': '3%',
        'work_environment': 'office',
        'personality_fit': ['creative', 'artistic', 'detail-oriented'],
        'job_outlook': 'Good',
        'related_careers': ['UX Designer', 'Web Designer', 'Art Director']
    },
    {
        'id': 4,
        'name': 'Mechanical Engineer',
        'category': 'Engineering',
        'description': 'Design, develop, build, and test mechanical and thermal sensors and devices including tools, engines, and machines.',
        'detailed_description': 'Mechanical engineers apply principles of physics and materials science to design, analyze, manufacture, and maintain mechanical systems. They work on everything from tiny components to large-scale machinery.',
        'required_skills': ['mathematics', 'physics', 'CAD software', 'problem solving', 'analytical thinking', 'project management'],
        'interests': ['engineering', 'mathematics', 'physics', 'problem solving', 'innovation'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 65000, 'max': 120000, 'currency': 'USD'},
        'growth_rate': '7%',
        'work_environment': 'office',
        'personality_fit': ['analytical', 'practical', 'detail-oriented'],
        'job_outlook': 'Good',
        'related_careers': ['Aerospace Engineer', 'Civil Engineer', 'Industrial Engineer']
    },
    {
        'id': 5,
        'name': 'Registered Nurse',
        'category': 'Healthcare',
        'description': 'Provide and coordinate patient care, educate patients about health conditions, and provide emotional support to patients and families.',
        'detailed_description': 'Registered nurses are healthcare professionals who assess patient health problems and needs, develop nursing care plans, and maintain medical records. They work in hospitals, clinics, and various healthcare settings.',
        'required_skills': ['patient care', 'medical knowledge', 'compassion', 'communication', 'attention to detail', 'emotional stability'],
        'interests': ['healthcare', 'helping others', 'science', 'medicine', 'patient care'],
        'education_required': 'Bachelor\'s Degree or Associate Degree',
        'salary_range': {'min': 60000, 'max': 95000, 'currency': 'USD'},
        'growth_rate': '9%',
        'work_environment': 'hospital',
        'personality_fit': ['compassionate', 'detail-oriented', 'patient'],
        'job_outlook': 'Excellent',
        'related_careers': ['Physician Assistant', 'Nurse Practitioner', 'Medical Assistant']
    },
    {
        'id': 6,
        'name': 'Marketing Manager',
        'category': 'Business',
        'description': 'Plan, direct, and coordinate marketing policies and programs to identify potential markets and drive product demand.',
        'detailed_description': 'Marketing managers develop strategies to promote products and services. They analyze market trends, oversee advertising campaigns, and work to enhance brand presence.',
        'required_skills': ['marketing strategy', 'communication', 'analytics', 'creativity', 'leadership', 'digital marketing'],
        'interests': ['business', 'marketing', 'communication', 'creativity', 'strategy'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 70000, 'max': 140000, 'currency': 'USD'},
        'growth_rate': '10%',
        'work_environment': 'office',
        'personality_fit': ['outgoing', 'creative', 'strategic'],
        'job_outlook': 'Good',
        'related_careers': ['Brand Manager', 'Digital Marketing Manager', 'Product Manager']
    },
    {
        'id': 7,
        'name': 'Financial Analyst',
        'category': 'Finance',
        'description': 'Provide guidance to businesses and individuals making investment decisions by assessing the performance of stocks, bonds, and other investments.',
        'detailed_description': 'Financial analysts evaluate investment opportunities, analyze financial data, and make recommendations for portfolio management. They help organizations make sound financial decisions.',
        'required_skills': ['financial analysis', 'excel', 'analytical thinking', 'mathematics', 'attention to detail', 'communication'],
        'interests': ['finance', 'mathematics', 'economics', 'analysis', 'business'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 60000, 'max': 110000, 'currency': 'USD'},
        'growth_rate': '6%',
        'work_environment': 'office',
        'personality_fit': ['analytical', 'detail-oriented', 'logical'],
        'job_outlook': 'Good',
        'related_careers': ['Investment Banker', 'Accountant', 'Financial Advisor']
    },
    {
        'id': 8,
        'name': 'Teacher',
        'category': 'Education',
        'description': 'Educate students in various subjects, create lesson plans, assess student progress, and foster a positive learning environment.',
        'detailed_description': 'Teachers play a crucial role in shaping future generations. They develop curriculum, deliver engaging lessons, assess student learning, and provide support to help students succeed.',
        'required_skills': ['communication', 'patience', 'creativity', 'subject expertise', 'classroom management', 'empathy'],
        'interests': ['education', 'helping others', 'learning', 'communication', 'mentoring'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 40000, 'max': 75000, 'currency': 'USD'},
        'growth_rate': '4%',
        'work_environment': 'school',
        'personality_fit': ['patient', 'compassionate', 'organized'],
        'job_outlook': 'Good',
        'related_careers': ['School Counselor', 'Principal', 'Education Consultant']
    },
    {
        'id': 9,
        'name': 'Civil Engineer',
        'category': 'Engineering',
        'description': 'Design, build, and maintain infrastructure projects such as roads, bridges, buildings, and water supply systems.',
        'detailed_description': 'Civil engineers plan, design, and oversee construction of infrastructure projects. They ensure structures are safe, sustainable, and meet community needs.',
        'required_skills': ['mathematics', 'physics', 'CAD software', 'project management', 'problem solving', 'communication'],
        'interests': ['engineering', 'construction', 'infrastructure', 'problem solving', 'sustainability'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 65000, 'max': 115000, 'currency': 'USD'},
        'growth_rate': '8%',
        'work_environment': 'mixed',
        'personality_fit': ['analytical', 'practical', 'organized'],
        'job_outlook': 'Good',
        'related_careers': ['Structural Engineer', 'Construction Manager', 'Urban Planner']
    },
    {
        'id': 10,
        'name': 'UX/UI Designer',
        'category': 'Technology',
        'description': 'Design user interfaces and experiences for digital products, ensuring they are intuitive, accessible, and visually appealing.',
        'detailed_description': 'UX/UI designers research user needs, create wireframes and prototypes, and design interfaces that provide seamless user experiences across web and mobile platforms.',
        'required_skills': ['user research', 'wireframing', 'prototyping', 'design tools', 'empathy', 'creativity'],
        'interests': ['design', 'technology', 'psychology', 'user experience', 'problem solving'],
        'education_required': 'Bachelor\'s Degree or Portfolio',
        'salary_range': {'min': 65000, 'max': 130000, 'currency': 'USD'},
        'growth_rate': '13%',
        'work_environment': 'office',
        'personality_fit': ['creative', 'empathetic', 'detail-oriented'],
        'job_outlook': 'Excellent',
        'related_careers': ['Product Designer', 'Interaction Designer', 'Visual Designer']
    },
    {
        'id': 11,
        'name': 'Psychologist',
        'category': 'Healthcare',
        'description': 'Study mental processes and human behavior, provide therapy and counseling, and help people overcome psychological challenges.',
        'detailed_description': 'Psychologists assess, diagnose, and treat mental health conditions. They conduct research, provide therapy, and help individuals improve their mental well-being.',
        'required_skills': ['empathy', 'communication', 'analytical thinking', 'research', 'listening', 'patience'],
        'interests': ['psychology', 'helping others', 'human behavior', 'mental health', 'research'],
        'education_required': 'Doctoral Degree',
        'salary_range': {'min': 60000, 'max': 120000, 'currency': 'USD'},
        'growth_rate': '8%',
        'work_environment': 'office',
        'personality_fit': ['empathetic', 'analytical', 'patient'],
        'job_outlook': 'Good',
        'related_careers': ['Clinical Social Worker', 'Psychiatrist', 'Counselor']
    },
    {
        'id': 12,
        'name': 'Accountant',
        'category': 'Finance',
        'description': 'Prepare and examine financial records, ensure accuracy, and ensure taxes are paid properly and on time.',
        'detailed_description': 'Accountants manage financial records, prepare tax documents, analyze budgets, and provide financial advice to organizations and individuals.',
        'required_skills': ['accounting', 'mathematics', 'attention to detail', 'excel', 'analytical thinking', 'organization'],
        'interests': ['finance', 'mathematics', 'organization', 'analysis', 'business'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 55000, 'max': 95000, 'currency': 'USD'},
        'growth_rate': '6%',
        'work_environment': 'office',
        'personality_fit': ['detail-oriented', 'organized', 'analytical'],
        'job_outlook': 'Good',
        'related_careers': ['Auditor', 'Tax Consultant', 'Financial Controller']
    },
    {
        'id': 13,
        'name': 'Architect',
        'category': 'Engineering',
        'description': 'Design buildings and structures, create detailed plans, and oversee construction to ensure designs are implemented correctly.',
        'detailed_description': 'Architects combine artistic vision with technical knowledge to design functional and aesthetically pleasing buildings. They work on residential, commercial, and public projects.',
        'required_skills': ['design', 'CAD software', 'creativity', 'mathematics', 'communication', 'project management'],
        'interests': ['architecture', 'design', 'creativity', 'construction', 'art'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 60000, 'max': 120000, 'currency': 'USD'},
        'growth_rate': '4%',
        'work_environment': 'office',
        'personality_fit': ['creative', 'detail-oriented', 'practical'],
        'job_outlook': 'Good',
        'related_careers': ['Landscape Architect', 'Interior Designer', 'Urban Planner']
    },
    {
        'id': 14,
        'name': 'Content Writer',
        'category': 'Creative Arts',
        'description': 'Create engaging written content for websites, blogs, marketing materials, and various digital platforms.',
        'detailed_description': 'Content writers craft compelling narratives, articles, and copy that engage audiences and drive business objectives. They research topics, optimize for SEO, and adapt writing styles for different platforms.',
        'required_skills': ['writing', 'research', 'creativity', 'SEO', 'communication', 'grammar'],
        'interests': ['writing', 'communication', 'creativity', 'research', 'storytelling'],
        'education_required': 'Bachelor\'s Degree',
        'salary_range': {'min': 40000, 'max': 75000, 'currency': 'USD'},
        'growth_rate': '9%',
        'work_environment': 'remote',
        'personality_fit': ['creative', 'detail-oriented', 'curious'],
        'job_outlook': 'Good',
        'related_careers': ['Copywriter', 'Technical Writer', 'Editor']
    },
    {
        'id': 15,
        'name': 'Pharmacist',
        'category': 'Healthcare',
        'description': 'Dispense prescription medications, provide information to patients about medications and their use, and advise healthcare professionals.',
        'detailed_description': 'Pharmacists are medication experts who ensure safe and effective use of pharmaceuticals. They counsel patients, collaborate with healthcare teams, and manage pharmacy operations.',
        'required_skills': ['pharmaceutical knowledge', 'attention to detail', 'communication', 'chemistry', 'patient care', 'analytical thinking'],
        'interests': ['healthcare', 'chemistry', 'helping others', 'science', 'medicine'],
        'education_required': 'Doctoral Degree',
        'salary_range': {'min': 90000, 'max': 140000, 'currency': 'USD'},
        'growth_rate': '2%',
        'work_environment': 'pharmacy',
        'personality_fit': ['detail-oriented', 'helpful', 'analytical'],
        'job_outlook': 'Good',
        'related_careers': ['Clinical Pharmacist', 'Pharmacy Manager', 'Pharmaceutical Scientist']
    }
]

def get_all_careers():
    """Return all careers in the database"""
    return CAREER_DATABASE

def get_career_by_id(career_id):
    """Get a specific career by ID"""
    for career in CAREER_DATABASE:
        if career['id'] == career_id:
            return career
    return None

def get_careers_by_category(category):
    """Get all careers in a specific category"""
    return [career for career in CAREER_DATABASE if career['category'] == category]

def get_all_categories():
    """Get list of all unique categories"""
    return list(set(career['category'] for career in CAREER_DATABASE))

def get_careers_by_education(education_level):
    """Get careers matching education level"""
    return [career for career in CAREER_DATABASE if career['education_required'] == education_level]

def search_careers(keyword):
    """Search careers by keyword in name or description"""
    keyword = keyword.lower()
    results = []
    for career in CAREER_DATABASE:
        if (keyword in career['name'].lower() or 
            keyword in career['description'].lower() or
            keyword in career['category'].lower()):
            results.append(career)
    return results
