
PROJECT_DATABASE = {

    "react": {
        "title": "React Expense Tracker",
        "description": "Build an interactive expense tracker with charts, filters and monthly spending summaries.",
        "difficulty": "Beginner",
        "duration": "5-7 days",
        "technologies": ["React", "JavaScript", "Chart.js"]
    },

    "python": {
        "title": "Personal Finance Automation Tool",
        "description": "Develop a Python application to track expenses and generate financial reports.",
        "difficulty": "Beginner",
        "duration": "3-5 days",
        "technologies": ["Python", "Pandas", "Matplotlib"]
    },

    "java": {
        "title": "Library Management System",
        "description": "Build a system to manage books, students and borrowing records using object-oriented programming.",
        "difficulty": "Beginner",
        "duration": "5-7 days",
        "technologies": ["Java", "OOP", "MySQL"]
    },

    "javascript": {
        "title": "Interactive Weather Dashboard",
        "description": "Create a weather dashboard that retrieves and displays weather information using an API.",
        "difficulty": "Beginner",
        "duration": "3-5 days",
        "technologies": ["JavaScript", "HTML", "CSS", "REST API"]
    },

    "sql": {
        "title": "E-Commerce Database Management System",
        "description": "Design a relational database for products, customers, orders and payments.",
        "difficulty": "Beginner",
        "duration": "4-6 days",
        "technologies": ["SQL", "MySQL", "DBMS"]
    },

    "spring boot": {
        "title": "Employee Management System",
        "description": "Develop REST APIs to create, update, retrieve and delete employee records.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["Java", "Spring Boot", "MySQL"]
    },

    "docker": {
        "title": "Containerized Web Application",
        "description": "Package a Flask application into a Docker container for consistent deployment.",
        "difficulty": "Intermediate",
        "duration": "3-5 days",
        "technologies": ["Docker", "Python", "Flask"]
    },

    "aws": {
        "title": "Cloud-Based File Storage Application",
        "description": "Build a web application to upload and retrieve files using cloud storage.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["AWS", "S3", "Python", "Flask"]
    },

    "machine learning": {
        "title": "Customer Churn Prediction System",
        "description": "Train a machine learning model to predict whether customers may stop using a service.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["Python", "Pandas", "Scikit-learn"]
    },

    "deep learning": {
        "title": "Image Classification System",
        "description": "Train a convolutional neural network to classify images into different categories.",
        "difficulty": "Advanced",
        "duration": "10-14 days",
        "technologies": ["Python", "TensorFlow", "CNN"]
    },

    "nlp": {
        "title": "AI Research Paper Analyzer",
        "description": "Extract important keywords and generate summaries from research documents.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["Python", "NLP", "spaCy"]
    },

    "mongodb": {
        "title": "Full Stack Task Management System",
        "description": "Develop a task management application with a NoSQL database.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["MongoDB", "Node.js", "React"]
    },

    "flask": {
        "title": "Personal Finance Dashboard",
        "description": "Create a web application for tracking income, expenses and savings.",
        "difficulty": "Beginner",
        "duration": "5-7 days",
        "technologies": ["Python", "Flask", "SQLite"]
    },

    "rest api": {
        "title": "Student Management REST API",
        "description": "Develop API endpoints to manage student information and test them using Postman.",
        "difficulty": "Intermediate",
        "duration": "5-7 days",
        "technologies": ["Python", "Flask", "REST API", "Postman"]
    },

    "git": {
        "title": "Collaborative Software Development Project",
        "description": "Create a GitHub repository and practice branching, merging and pull requests.",
        "difficulty": "Beginner",
        "duration": "2-3 days",
        "technologies": ["Git", "GitHub"]
    },

    "data structures": {
        "title": "Data Structure Visualizer",
        "description": "Create visual demonstrations of stacks, queues, linked lists and trees.",
        "difficulty": "Intermediate",
        "duration": "5-7 days",
        "technologies": ["JavaScript", "HTML", "CSS", "DSA"]
    },

    "algorithms": {
        "title": "Pathfinding Algorithm Visualizer",
        "description": "Compare BFS, DFS, Dijkstra and A* algorithms using an interactive grid.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["Python", "Algorithms", "JavaScript"]
    },

    "iot": {
        "title": "Smart Home Monitoring System",
        "description": "Monitor temperature, motion and environmental conditions through a dashboard.",
        "difficulty": "Intermediate",
        "duration": "7-10 days",
        "technologies": ["ESP32", "Sensors", "Firebase"]
    },

    "power bi": {
        "title": "Business Sales Analytics Dashboard",
        "description": "Analyze sales data and visualize revenue, trends and business performance.",
        "difficulty": "Beginner",
        "duration": "3-5 days",
        "technologies": ["Power BI", "Excel", "Data Analytics"]
    }

}


def recommend_projects(missing_skills):

    recommendations = []

    for skill in missing_skills:

        if skill in PROJECT_DATABASE:

            project = PROJECT_DATABASE[skill].copy()

            project["skill"] = skill

            recommendations.append(project)

        else:

            recommendations.append({
                "skill": skill,
                "title": f"Practical {skill.title()} Project",
                "description": f"Develop a small practical application to gain hands-on experience with {skill}.",
                "difficulty": "Varies",
                "duration": "Varies",
                "technologies": [skill]
            })

    return recommendations
