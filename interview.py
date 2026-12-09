
QUESTION_BANK = {

    "python": [
        (
            "Beginner",
            "What is the difference between a list and a tuple?",
            "A list is mutable, while a tuple is immutable."
        ),
        (
            "Intermediate",
            "What are decorators in Python?",
            "Decorators wrap functions or classes to extend their behaviour without directly modifying their original implementation."
        ),
        (
            "Coding",
            "Write a Python program to reverse a string.",
            "text = 'hello'\nprint(text[::-1])"
        )
    ],

    "java": [
        (
            "Beginner",
            "What are the four pillars of OOP?",
            "Encapsulation, abstraction, inheritance and polymorphism."
        ),
        (
            "Intermediate",
            "What is the difference between method overloading and overriding?",
            "Overloading uses the same method name with different parameter lists. Overriding provides a new implementation of an inherited instance method."
        ),
        (
            "Coding",
            "Write Java code to check whether a number is even.",
            "int n = 10;\nSystem.out.println(n % 2 == 0 ? \"Even\" : \"Odd\");"
        )
    ],

    "sql": [
        (
            "Beginner",
            "What is a primary key?",
            "A primary key uniquely identifies each row in a table and cannot contain NULL values."
        ),
        (
            "Intermediate",
            "What is the difference between INNER JOIN and LEFT JOIN?",
            "INNER JOIN returns matching rows from both tables. LEFT JOIN returns all rows from the left table and matching rows from the right table."
        ),
        (
            "Coding",
            "Write a query to find the second highest distinct salary.",
            "SELECT MAX(salary)\nFROM employees\nWHERE salary < (SELECT MAX(salary) FROM employees);"
        )
    ],

    "javascript": [
        (
            "Beginner",
            "What is the difference between let, const and var?",
            "let and const are block-scoped. var is function-scoped. const prevents reassignment of the variable."
        ),
        (
            "Intermediate",
            "What is asynchronous programming?",
            "It allows operations such as network requests to complete without blocking the main execution flow."
        ),
        (
            "Coding",
            "Write JavaScript code to reverse an array.",
            "const arr = [1, 2, 3];\nconsole.log(arr.reverse());"
        )
    ],

    "react": [
        (
            "Beginner",
            "What is React?",
            "React is a JavaScript library for building component-based user interfaces."
        ),
        (
            "Intermediate",
            "What is the difference between props and state?",
            "Props are inputs passed to a component. State is data managed by the component."
        ),
        (
            "Advanced",
            "What is the purpose of useEffect?",
            "useEffect synchronizes a component with external systems, such as network requests, subscriptions or browser APIs."
        )
    ],

    "docker": [
        (
            "Beginner",
            "What is Docker?",
            "Docker is a platform for packaging and running applications in containers."
        ),
        (
            "Intermediate",
            "What is the difference between an image and a container?",
            "An image is a packaged template. A container is an instance created from an image."
        ),
        (
            "Advanced",
            "What is Docker Compose?",
            "Docker Compose defines and manages multi-container applications using a configuration file."
        )
    ],

    "aws": [
        (
            "Beginner",
            "What is AWS?",
            "Amazon Web Services is a cloud computing platform offering computing, storage, database and other services."
        ),
        (
            "Intermediate",
            "What is the difference between EC2 and S3?",
            "EC2 provides virtual computing instances. S3 provides object storage."
        ),
        (
            "Advanced",
            "What is IAM?",
            "Identity and Access Management controls authentication and authorization for AWS resources."
        )
    ],

    "machine learning": [
        (
            "Beginner",
            "What is supervised learning?",
            "Supervised learning trains a model using labelled examples."
        ),
        (
            "Intermediate",
            "What is overfitting?",
            "Overfitting occurs when a model learns training-specific patterns or noise and performs poorly on unseen data."
        ),
        (
            "Advanced",
            "Explain precision and recall.",
            "Precision measures the proportion of predicted positives that are correct. Recall measures the proportion of actual positives correctly identified."
        )
    ],

    "nlp": [
        (
            "Beginner",
            "What is Natural Language Processing?",
            "NLP enables computers to process, analyse and generate human language."
        ),
        (
            "Intermediate",
            "What is TF-IDF?",
            "TF-IDF assigns weights to terms based on their frequency in a document and rarity across a collection of documents."
        ),
        (
            "Advanced",
            "What are sentence embeddings?",
            "Sentence embeddings are numerical vector representations that capture information about the meaning of text."
        )
    ],

    "data structures": [
        (
            "Beginner",
            "What is the difference between a stack and a queue?",
            "A stack follows LIFO. A queue follows FIFO."
        ),
        (
            "Intermediate",
            "What is the time complexity of binary search?",
            "O(log n) on a sorted array."
        ),
        (
            "Coding",
            "Write Python code to find the largest element in an array.",
            "arr = [10, 30, 20]\nprint(max(arr))"
        )
    ],

    "git": [
        (
            "Beginner",
            "What is Git?",
            "Git is a distributed version control system."
        ),
        (
            "Intermediate",
            "What is the difference between git fetch and git pull?",
            "Fetch downloads remote changes without integrating them. Pull fetches and integrates changes into the current branch."
        ),
        (
            "Advanced",
            "What is a merge conflict?",
            "A merge conflict occurs when Git cannot automatically reconcile competing changes."
        )
    ],

    "rest api": [
        (
            "Beginner",
            "What is a REST API?",
            "A REST API exposes resources using REST architectural principles, commonly through HTTP."
        ),
        (
            "Intermediate",
            "Explain GET, POST, PUT and DELETE.",
            "GET retrieves resources, POST submits data, PUT replaces a resource representation and DELETE removes a resource."
        ),
        (
            "Advanced",
            "What is idempotency?",
            "An operation is idempotent when repeating the same request has the same intended effect as performing it once."
        )
    ],

    "spring boot": [
        (
            "Beginner",
            "What is Spring Boot?",
            "Spring Boot simplifies the development of Spring applications using auto-configuration and starter dependencies."
        ),
        (
            "Intermediate",
            "What is dependency injection?",
            "Dependency injection supplies an object's dependencies externally instead of requiring the object to construct them."
        ),
        (
            "Advanced",
            "What is a REST controller?",
            "A REST controller handles HTTP requests and returns response data, commonly as JSON."
        )
    ],

    "flask": [
        (
            "Beginner",
            "What is Flask?",
            "Flask is a lightweight Python web framework."
        ),
        (
            "Intermediate",
            "What is routing in Flask?",
            "Routing maps URL paths to Python view functions."
        ),
        (
            "Advanced",
            "What is Jinja?",
            "Jinja is a template engine used to generate dynamic HTML using backend data."
        )
    ]

}


def generate_interview_questions(matched_skills, missing_skills):

    questions = []

    missing = {
        skill.lower() for skill in missing_skills
    }

    all_skills = sorted({
        skill.lower()
        for skill in list(matched_skills) + list(missing_skills)
    })

    # Prioritize missing skills
    all_skills.sort(
        key=lambda skill: (skill not in missing, skill)
    )

    for skill in all_skills:

        skill_questions = QUESTION_BANK.get(skill, [
            (
                "Beginner",
                f"What is {skill} and where is it used?",
                "Review the official documentation and prepare a definition with a practical example."
            ),
            (
                "Intermediate",
                f"How would you use {skill} in a real-world project?",
                "Explain a relevant use case, implementation approach and possible challenges."
            )
        ])

        for difficulty, question, answer in skill_questions:

            questions.append({
                "skill": skill,
                "difficulty": difficulty,
                "question": question,
                "answer": answer,
                "priority": skill in missing
            })

    return questions
