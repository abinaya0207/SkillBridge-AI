
import time
import csv

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from skill_analyzer import extract_skills


# ==========================================
# TEST DATASET
# ==========================================

TEST_DATA = [

    (
        "Experienced in Python, Java and SQL.",
        ["python", "java", "sql"]
    ),

    (
        "Frontend developer skilled in HTML, CSS, "
        "JavaScript and React.",
        ["html", "css", "javascript", "react"]
    ),

    (
        "Experience with Flask, Django and REST API.",
        ["flask", "django", "rest api"]
    ),

    (
        "Knowledge of machine learning, deep learning "
        "and natural language processing.",
        ["machine learning", "deep learning", "nlp"]
    ),

    (
        "Worked with Docker, Kubernetes and AWS.",
        ["docker", "kubernetes", "aws"]
    ),

    (
        "Database experience in MySQL, MongoDB "
        "and PostgreSQL.",
        ["mysql", "mongodb", "postgresql"]
    ),

    (
        "Strong knowledge of C, C++ and Java.",
        ["c", "c++", "java"]
    ),

    (
        "Experience in Pandas, NumPy and Scikit-learn.",
        ["pandas", "numpy", "scikit-learn"]
    ),

    (
        "Developed applications using React.js "
        "and Node.js.",
        ["react", "node.js"]
    ),

    (
        "Knowledge of operating systems, DBMS "
        "and computer networks.",
        ["operating systems", "dbms", "computer networks"]
    ),

    (
        "Built applications using Firebase and IoT.",
        ["firebase", "iot"]
    ),

    (
        "Experience with TensorFlow and PyTorch.",
        ["tensorflow", "pytorch"]
    ),

    (
        "Skilled in Excel, Power BI and Tableau.",
        ["excel", "power bi", "tableau"]
    ),

    (
        "Experience with Git, GitHub and Linux.",
        ["git", "github", "linux"]
    ),

    (
        "Backend development using Java, Spring Boot "
        "and RESTful APIs.",
        ["java", "spring boot", "rest api"]
    ),

    (
        "Knowledge of Amazon Web Services and Azure.",
        ["aws", "azure"]
    ),

    (
        "The candidate enjoys reading books "
        "and travelling.",
        []
    ),

    (
        "Excellent problem-solving and communication "
        "skills.",
        ["problem solving", "communication"]
    ),

    (
        "I visited Java island during my vacation.",
        []
    ),

    (
        "I have no experience with Docker or Kubernetes.",
        []
    )

]


# ==========================================
# OUTPUT FOLDER
# ==========================================

OUTPUT_DIR = Path(__file__).parent / "evaluation_results"

OUTPUT_DIR.mkdir(exist_ok=True)


# ==========================================
# EVALUATE SKILL EXTRACTION
# ==========================================

def evaluate_model():

    all_expected = []

    all_predicted = []

    test_results = []

    execution_times = []


    print("\n" + "=" * 60)

    print("SKILLBRIDGE AI - NLP EVALUATION")

    print("=" * 60)


    # RUN EACH TEST CASE

    for index, (text, expected) in enumerate(
        TEST_DATA,
        start=1
    ):

        expected = set(expected)

        start_time = time.perf_counter()

        predicted = set(extract_skills(text))

        end_time = time.perf_counter()


        elapsed_time = (
            end_time - start_time
        ) * 1000


        execution_times.append(elapsed_time)

        all_expected.append(expected)

        all_predicted.append(predicted)


        true_positive = expected & predicted

        false_positive = predicted - expected

        false_negative = expected - predicted


        status = (
            "PASS"
            if expected == predicted
            else "FAIL"
        )


        print(f"\nTest Case {index}: {status}")

        print("Input:", text)

        print("Expected:", sorted(expected))

        print("Detected:", sorted(predicted))

        print("Correct:", sorted(true_positive))

        print("Incorrect:", sorted(false_positive))

        print("Missed:", sorted(false_negative))

        print(f"Time: {elapsed_time:.3f} ms")


        test_results.append({

            "test_case": index,

            "input_text": text,

            "expected_skills": ", ".join(
                sorted(expected)
            ),

            "predicted_skills": ", ".join(
                sorted(predicted)
            ),

            "false_positives": ", ".join(
                sorted(false_positive)
            ),

            "false_negatives": ", ".join(
                sorted(false_negative)
            ),

            "status": status,

            "execution_time_ms": round(
                elapsed_time, 4
            )

        })


    # CREATE COMMON SKILL LABELS

    skill_labels = sorted(

        set().union(
            *all_expected,
            *all_predicted
        )

    )


    # CONVERT SKILL SETS INTO BINARY VALUES

    y_true = []

    y_pred = []


    for expected, predicted in zip(
        all_expected,
        all_predicted
    ):

        for skill in skill_labels:

            y_true.append(
                int(skill in expected)
            )

            y_pred.append(
                int(skill in predicted)
            )


    # CALCULATE EVALUATION METRICS

    accuracy = accuracy_score(
        y_true, y_pred
    )

    precision = precision_score(
        y_true,
        y_pred,
        zero_division=0
    )

    recall = recall_score(
        y_true,
        y_pred,
        zero_division=0
    )

    f1 = f1_score(
        y_true,
        y_pred,
        zero_division=0
    )


    # EXACT MATCH ACCURACY

    passed_tests = sum(

        result["status"] == "PASS"

        for result in test_results

    )


    exact_match = (
        passed_tests / len(TEST_DATA)
    )


    average_time = (
        sum(execution_times)
        / len(execution_times)
    )


    # CONFUSION MATRIX

    matrix = confusion_matrix(
        y_true,
        y_pred,
        labels=[0, 1]
    )

    tn, fp, fn, tp = matrix.ravel()


    # DISPLAY FINAL RESULTS

    print("\n" + "=" * 60)

    print("FINAL EVALUATION RESULTS")

    print("=" * 60)

    print(f"Total Tests       : {len(TEST_DATA)}")

    print(f"Passed Tests      : {passed_tests}")

    print(
        f"Failed Tests      : "
        f"{len(TEST_DATA) - passed_tests}"
    )

    print(f"Accuracy          : {accuracy * 100:.2f}%")

    print(f"Precision         : {precision * 100:.2f}%")

    print(f"Recall            : {recall * 100:.2f}%")

    print(f"F1-Score          : {f1 * 100:.2f}%")

    print(f"Exact Match       : {exact_match * 100:.2f}%")

    print(f"Average Time      : {average_time:.4f} ms")


    print("\nCONFUSION MATRIX")

    print(f"True Positives    : {tp}")

    print(f"True Negatives    : {tn}")

    print(f"False Positives   : {fp}")

    print(f"False Negatives   : {fn}")


    # SAVE METRICS

    metrics = {

        "Accuracy": accuracy,

        "Precision": precision,

        "Recall": recall,

        "F1-Score": f1,

        "Exact Match": exact_match

    }


    # GENERATE OUTPUT FILES

    save_test_results(test_results)

    save_summary(
        metrics,
        passed_tests,
        average_time,
        tp,
        tn,
        fp,
        fn
    )

    generate_metrics_graph(metrics)

    generate_confusion_matrix(matrix)


    print("\nEvaluation completed successfully.")

    print("Results saved in:")

    print(OUTPUT_DIR)


# ==========================================
# SAVE INDIVIDUAL TEST RESULTS
# ==========================================

def save_test_results(results):

    file_path = OUTPUT_DIR / "test_results.csv"

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(

            file,

            fieldnames=list(results[0].keys())

        )

        writer.writeheader()

        writer.writerows(results)


# ==========================================
# SAVE EVALUATION SUMMARY
# ==========================================

def save_summary(
    metrics,
    passed_tests,
    average_time,
    tp,
    tn,
    fp,
    fn
):

    file_path = OUTPUT_DIR / "evaluation_summary.txt"

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "SKILLBRIDGE AI - EVALUATION REPORT\n"
        )

        file.write("=" * 45 + "\n")

        file.write(
            f"Total Tests: {len(TEST_DATA)}\n"
        )

        file.write(
            f"Passed Tests: {passed_tests}\n"
        )

        file.write(
            f"Failed Tests: "
            f"{len(TEST_DATA) - passed_tests}\n\n"
        )


        for name, value in metrics.items():

            file.write(
                f"{name}: {value * 100:.2f}%\n"
            )


        file.write(
            f"\nAverage Execution Time: "
            f"{average_time:.4f} ms\n"
        )

        file.write(f"\nTrue Positives: {tp}\n")

        file.write(f"True Negatives: {tn}\n")

        file.write(f"False Positives: {fp}\n")

        file.write(f"False Negatives: {fn}\n")


        file.write(
            "\nEvaluation Scope:\n"
            "Rule-based skill extraction on a small "
            "manually labelled synthetic dataset.\n"
            "These results do not evaluate MiniLM "
            "semantic similarity or hiring outcomes.\n"
        )


# ==========================================
# GENERATE PERFORMANCE GRAPH
# ==========================================

def generate_metrics_graph(metrics):

    names = list(metrics.keys())

    values = [
        value * 100
        for value in metrics.values()
    ]


    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        names,
        values,
        color=[
            "#4f46e5",
            "#2563eb",
            "#0891b2",
            "#059669",
            "#7c3aed"
        ]
    )


    plt.ylim(0, 110)

    plt.ylabel("Percentage (%)")

    plt.title(
        "SkillBridge AI - Skill Extraction Evaluation"
    )

    plt.grid(
        axis="y",
        alpha=0.2
    )


    for bar, value in zip(bars, values):

        plt.text(

            bar.get_x() + bar.get_width() / 2,

            value + 2,

            f"{value:.2f}%",

            ha="center",

            fontweight="bold"

        )


    plt.tight_layout()

    plt.savefig(

        OUTPUT_DIR / "performance_metrics.png",

        dpi=300,

        bbox_inches="tight"

    )

    plt.close()


# ==========================================
# GENERATE CONFUSION MATRIX GRAPH
# ==========================================

def generate_confusion_matrix(matrix):

    display = ConfusionMatrixDisplay(

        confusion_matrix=matrix,

        display_labels=[
            "Skill Absent",
            "Skill Present"
        ]

    )


    fig, ax = plt.subplots(
        figsize=(7, 6)
    )


    display.plot(

        cmap="Blues",

        ax=ax,

        values_format="d",

        colorbar=False

    )


    plt.title(
        "SkillBridge AI - Confusion Matrix"
    )

    plt.tight_layout()

    plt.savefig(

        OUTPUT_DIR / "confusion_matrix.png",

        dpi=300,

        bbox_inches="tight"

    )

    plt.close()


# ==========================================
# RUN EVALUATION
# ==========================================

if __name__ == "__main__":

    evaluate_model()
