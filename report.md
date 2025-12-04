
# EdTech Personalised Learning Assistant: Project Report

## 1. Introduction & Methodology

This report outlines the development of a personalized learning assistant designed to identify student weaknesses and recommend tailored study plans. The system is built upon a data-driven approach, analyzing student performance metrics to create actionable insights.

The methodology follows these core steps:
1.  **Data Simulation:** A synthetic dataset was generated to mimic real-world student performance, including metrics like topic-wise accuracy, time taken, and question difficulty.
2.  **Weakness Scoring:** A quantitative model was developed to score each student's weakness in various topics.
3.  **Recommendation Generation:** Based on identified weaknesses, a recommendation engine suggests relevant learning resources.
4.  **Dashboard Interface:** A Streamlit application was built to provide an interactive user interface for educators or students.

## 2. Weakness Scoring Model

The cornerstone of this system is the "weakness score," which is calculated per topic for each student. The formula is:

`weakness_score = (1 - accuracy) * avg_difficulty_weight`

-   **`accuracy`**: The proportion of correctly answered questions within a topic. A lower accuracy indicates a greater weakness.
-   **`avg_difficulty_weight`**: The average difficulty of the questions the student attempted for that topic. This factor gives more weight to struggles with difficult concepts. Difficulty levels are weighted numerically (Easy=1, Medium=2, Hard=3).

This model allows for a nuanced understanding of student performance, distinguishing between a student who struggles with easy material and one who is challenged by advanced topics.

## 3. Recommendation Engine

For topics where the weakness score exceeds a predefined threshold (e.g., 0.5), the system generates a set of recommendations, which include:

-   **Video Content:** Links to relevant educational videos (e.g., from Khan Academy).
-   **Practice Problems:** Suggestions for practice question sets with a progression from easy to hard.
-   **Reading Material:** References to textbook chapters or articles.

The future plan is to integrate a Large Language Model (LLM) to generate dynamic, multi-day study plans, providing a structured learning path for the student.

## 4. Limitations & Future Work

This project serves as a strong proof-of-concept, but has several limitations:

-   **Static Recommendations:** The current recommendations are based on a predefined template.
-   **No Forgetting Curve:** The model does not yet incorporate the Ebbinghaus forgetting curve to account for knowledge decay over time.
-   **LLM Integration:** The LLM-powered study plan generation is not yet implemented.
-   **Basic UI:** The dashboard is functional but could be enhanced with more detailed visualizations and progress tracking features.

Future work will focus on addressing these limitations, particularly by integrating an LLM to create truly dynamic and personalized study plans, and by incorporating more sophisticated pedagogical models into the weakness scoring algorithm.
