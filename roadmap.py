
ROADMAP_DATABASE = {

    "react": {
        "resource": "React Official Documentation",
        "url": "https://react.dev/learn",
        "topics": [
            "Learn JavaScript ES6 fundamentals",
            "Understand React components and JSX",
            "Learn props, state and event handling",
            "Practice useState and useEffect hooks",
            "Learn API integration and data fetching",
            "Build a React Expense Tracker",
            "Test the application and upload to GitHub"
        ]
    },

    "python": {
        "resource": "Python Official Tutorial",
        "url": "https://docs.python.org/3/tutorial/",
        "topics": [
            "Learn variables and data types",
            "Practice conditions and loops",
            "Learn lists, tuples, sets and dictionaries",
            "Understand functions and modules",
            "Learn object-oriented programming",
            "Practice file handling and exceptions",
            "Build a Python automation project"
        ]
    },

    "java": {
        "resource": "Java Learning Resources",
        "url": "https://dev.java/learn/",
        "topics": [
            "Learn Java syntax and data types",
            "Practice loops and conditional statements",
            "Understand classes and objects",
            "Learn inheritance and polymorphism",
            "Practice Java Collections",
            "Learn exception handling",
            "Build a Library Management System"
        ]
    },

    "javascript": {
        "resource": "MDN JavaScript Guide",
        "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
        "topics": [
            "Learn variables and data types",
            "Practice functions and arrays",
            "Understand objects and ES6 features",
            "Learn DOM manipulation",
            "Practice events and form validation",
            "Learn Fetch API and asynchronous programming",
            "Build an interactive weather dashboard"
        ]
    },

    "sql": {
        "resource": "SQLBolt Interactive Lessons",
        "url": "https://sqlbolt.com/",
        "topics": [
            "Understand relational databases",
            "Learn SELECT, WHERE and ORDER BY",
            "Practice INSERT, UPDATE and DELETE",
            "Learn aggregate functions and GROUP BY",
            "Understand joins and subqueries",
            "Learn normalization and constraints",
            "Build an e-commerce database"
        ]
    },

    "docker": {
        "resource": "Docker Official Documentation",
        "url": "https://docs.docker.com/get-started/",
        "topics": [
            "Understand containers and virtualization",
            "Install Docker and practice basic commands",
            "Learn Docker images and containers",
            "Create a Dockerfile for a Python application",
            "Learn Docker volumes and networking",
            "Understand Docker Compose",
            "Containerize an existing Flask project"
        ]
    },

    "aws": {
        "resource": "AWS Skill Builder",
        "url": "https://skillbuilder.aws/",
        "topics": [
            "Understand cloud computing fundamentals",
            "Learn AWS regions and availability zones",
            "Understand IAM and security permissions",
            "Learn Amazon S3 storage",
            "Understand EC2 and virtual servers",
            "Study AWS application deployment",
            "Build a cloud file storage project"
        ]
    },

    "spring boot": {
        "resource": "Spring Official Guides",
        "url": "https://spring.io/guides",
        "topics": [
            "Revise Java and object-oriented programming",
            "Understand Spring Framework fundamentals",
            "Create a Spring Boot application",
            "Learn REST controllers and endpoints",
            "Connect Spring Boot with a database",
            "Implement CRUD operations",
            "Build an Employee Management System"
        ]
    },

    "machine learning": {
        "resource": "Google Machine Learning Crash Course",
        "url": "https://developers.google.com/machine-learning/crash-course",
        "topics": [
            "Revise Python, NumPy and Pandas",
            "Understand supervised and unsupervised learning",
            "Learn data preprocessing",
            "Study regression algorithms",
            "Study classification algorithms",
            "Learn model evaluation metrics",
            "Build a customer churn prediction model"
        ]
    },

    "nlp": {
        "resource": "spaCy Learning Course",
        "url": "https://course.spacy.io/",
        "topics": [
            "Understand natural language processing",
            "Learn tokenization and text preprocessing",
            "Understand stop words and lemmatization",
            "Learn Bag of Words and TF-IDF",
            "Practice text classification",
            "Learn named entity recognition",
            "Build a research paper analyzer"
        ]
    },

    "mongodb": {
        "resource": "MongoDB Documentation",
        "url": "https://www.mongodb.com/docs/",
        "topics": [
            "Understand NoSQL databases",
            "Learn documents and collections",
            "Practice MongoDB CRUD operations",
            "Learn filtering and querying",
            "Understand aggregation pipelines",
            "Connect MongoDB to an application",
            "Build a task management system"
        ]
    },

    "git": {
        "resource": "Git Official Documentation",
        "url": "https://git-scm.com/doc",
        "topics": [
            "Understand version control",
            "Learn git init, add and commit",
            "Create a GitHub repository",
            "Learn push, pull and clone",
            "Understand branches and merging",
            "Practice resolving merge conflicts",
            "Publish a complete portfolio project"
        ]
    },

    "rest api": {
        "resource": "MDN HTTP Documentation",
        "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP",
        "topics": [
            "Understand HTTP and client-server architecture",
            "Learn GET, POST, PUT and DELETE methods",
            "Understand JSON and status codes",
            "Create API endpoints using Flask",
            "Test APIs using Postman",
            "Learn validation and error handling",
            "Build a Student Management REST API"
        ]
    },

    "data structures": {
        "resource": "VisuAlgo",
        "url": "https://visualgo.net/en",
        "topics": [
            "Practice arrays and strings",
            "Understand linked lists",
            "Learn stacks and queues",
            "Practice hash maps and sets",
            "Understand trees and binary search trees",
            "Learn graphs and traversal algorithms",
            "Build a data structure visualizer"
        ]
    },

    "flask": {
        "resource": "Flask Official Documentation",
        "url": "https://flask.palletsprojects.com/",
        "topics": [
            "Understand Flask and web servers",
            "Learn routing and view functions",
            "Create HTML templates using Jinja",
            "Handle GET and POST requests",
            "Connect Flask to SQLite",
            "Learn form validation and error handling",
            "Build a complete Flask web application"
        ]
    }

}


def generate_roadmap(missing_skills):

    roadmaps = []

    for skill in missing_skills:

        if skill in ROADMAP_DATABASE:

            data = ROADMAP_DATABASE[skill]

        else:

            data = {
                "resource": "Find official documentation",
                "url": "",
                "topics": [
                    f"Understand the fundamentals of {skill}",
                    f"Learn important concepts of {skill}",
                    "Practice beginner-level exercises",
                    "Explore practical examples",
                    "Apply concepts to a small project",
                    "Test and improve the project",
                    "Document the project and publish it"
                ]
            }

        days = []

        for index, topic in enumerate(data["topics"], start=1):

            days.append({
                "day": index,
                "task": topic
            })

        roadmaps.append({
            "skill": skill,
            "duration": len(days),
            "resource": data["resource"],
            "url": data["url"],
            "days": days
        })

    return roadmaps
