
import pandas as pd
import numpy as np
import os

def generate_student_data(num_students=20, questions_per_student=100):
    """Generates synthetic student performance data and saves it to a CSV file."""
    
    topics = ["Algebra", "Geometry", "Statistics", "Trigonometry", "Calculus"]
    difficulties = ["Easy", "Medium", "Hard"]
    difficulty_weights = {"Easy": 1, "Medium": 2, "Hard": 3}
    
    data = []
    
    for i in range(num_students):
        student_id = f"S{i+1:02d}"
        for j in range(questions_per_student):
            question_id = f"Q{j+1:03d}"
            topic = np.random.choice(topics)
            difficulty = np.random.choice(difficulties)
            
            # Simulate correctness based on topic and difficulty
            # Make some topics harder for certain students
            base_accuracy = 0.75
            if topic == "Algebra" and i % 5 == 0: # Student struggles with Algebra
                base_accuracy = 0.4
            if topic == "Trigonometry" and i % 3 == 0:
                 base_accuracy = 0.5
            
            accuracy = base_accuracy - (difficulty_weights[difficulty] * 0.1)
            correct = 1 if np.random.random() < accuracy else 0
            
            # Simulate time taken
            min_time = 20 + (difficulty_weights[difficulty] * 10)
            max_time = 60 + (difficulty_weights[difficulty] * 20)
            time_taken = np.random.randint(min_time, max_time)
            
            data.append([student_id, question_id, topic, difficulty, correct, time_taken])
            
    df = pd.DataFrame(data, columns=["student_id", "question_id", "topic", "difficulty", "correct", "time_taken"])
    
    # Create data directory if it doesn't exist
    if not os.path.exists("data"):
        os.makedirs("data")
        
    df.to_csv("data/student_data.csv", index=False)
    print("Synthetic data generated and saved to data/student_data.csv")

if __name__ == "__main__":
    generate_student_data()
