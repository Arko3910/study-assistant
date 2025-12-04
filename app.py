import gradio as gr
import pandas as pd
import numpy as np
from groq import Groq

# ----------------------------------------------------
# FUNCTION 1: Weakness calculation
# ----------------------------------------------------
def calculate_weakness(df, student_id):
    student_df = df[df['student_id'] == student_id]
    if student_df.empty:
        return None, None

    difficulty_weights = {"Easy": 1, "Medium": 2, "Hard": 3}
    student_df["difficulty_weight"] = student_df["difficulty"].map(difficulty_weights)

    topic_scores = {}
    explanation_text = ""

    for topic in student_df["topic"].unique():
        tdf = student_df[student_df["topic"] == topic]

        accuracy = tdf["correct"].mean()
        avg_time = tdf["time_taken"].mean()
        diff_weight = tdf["difficulty_weight"].mean()

        weakness_score = (1 - accuracy) * diff_weight

        topic_scores[topic] = round(weakness_score, 3)

        explanation_text += f"### **{topic}**\n"
        explanation_text += f"- **Accuracy:** {accuracy:.2f}\n"
        explanation_text += f"- **Avg Time:** {avg_time:.2f} sec\n"
        explanation_text += f"- **Difficulty Weight:** {diff_weight:.2f}\n"
        explanation_text += f"- **Weakness Score:** {weakness_score:.3f}\n\n"

    sorted_topics = sorted(topic_scores.items(), key=lambda x: x[1], reverse=True)
    return sorted_topics, explanation_text


# ----------------------------------------------------
# FUNCTION 2: Generate study plan using GROQ (Free)
# ----------------------------------------------------
def generate_study_plan(topic, api_key):
    try:
        client = Groq(api_key=api_key)

        prompt = f"""
Create a structured, bold, simple 5-day study plan for a student weak in {topic}.
Each day must include Goal, Tasks, Practice, and Metric.
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"**Error generating study plan:** {e}"



# ----------------------------------------------------
# FUNCTION 3: Main pipeline
# ----------------------------------------------------
def process_file(api_key, student_id, file):
    if file is None:
        return "**Upload a CSV file.**", "", ""

    df = pd.read_csv(file.name)
    weaknesses, explanation = calculate_weakness(df, student_id)

    if weaknesses is None:
        return "**Student ID not found in dataset.**", "", ""

    weak_topic, weak_score = weaknesses[0]
    study_plan = generate_study_plan(weak_topic, api_key)

    weakness_output = f"### **Primary Weak Topic: {weak_topic} (Score: {weak_score})**\n\n"
    weakness_output += "### **All Topic Scores:**\n"
    for t, s in weaknesses:
        weakness_output += f"- **{t} → {s}**\n"

    return weakness_output, explanation, study_plan


# ----------------------------------------------------
# UI SECTION — Fully Dark, Bold, High Visibility
# ----------------------------------------------------
with gr.Blocks(title="Study Assistant") as demo:

    gr.HTML("""
    <style>

    body {
        background: #000000 !important;
        color: #FFFFFF !important;
        font-weight: bold !important;
    }

    h1, h2, h3, h4, h5, h6, p, div, label {
        color: #FFFFFF !important;
        font-weight: 800 !important;
    }

    #title {
        text-align: center;
        font-size: 40px;
        font-weight: 900;
        margin-top: 10px;
        color: #4DB8FF !important;
    }

    .card {
        background: #111111;
        padding: 22px;
        border-radius: 16px;
        box-shadow: 0 0 14px rgba(0,150,255,0.25);
        margin-bottom: 22px;
        border: 1px solid #00A6FF;
        color: white !important;
    }

    input, textarea, .gr-textbox, .gr-file, .gr-box, .gr-input {
        background: #1A1A1A !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        border: 2px solid #00A6FF !important;
        padding: 12px !important;
        font-size: 16px !important;
        font-weight: bold !important;
    }

    .gr-markdown, .markdown-body {
        background: #1A1A1A !important;
        color: #FFFFFF !important;
        padding: 18px !important;
        border-radius: 12px !important;
        border: 2px solid #00A6FF !important;
        font-weight: bold !important;
        box-shadow: 0 0 12px rgba(0,150,255,0.15);
    }

    .gr-button {
        background: #00A6FF !important;
        color: #000 !important;
        font-weight: 900 !important;
        border-radius: 14px !important;
        padding: 14px !important;
        font-size: 18px !important;
        transition: 0.2s ease;
    }

    .gr-button:hover {
        background: #0090DB !important;
        transform: scale(1.05);
    }

    </style>
    """)

    gr.Markdown("<h1 id='title'>📘 AI STUDY ASSISTANT</h1>")
    gr.Markdown(
        "<div style='text-align:center; font-size:17px; margin-bottom:20px;'>"
        "Fully personalized. Fully AI-powered. Fully yours."
        "</div>"
    )

    with gr.Row():

        # LEFT SIDE INPUTS
        with gr.Column(scale=1):
            gr.Markdown("<div class='card'><h3>🔑 Groq API Key</h3></div>")
            api_key = gr.Textbox(placeholder="Enter Groq API Key (Free)", type="password")

            gr.Markdown("<div class='card'><h3>🧑 Student ID</h3></div>")
            student_id = gr.Textbox(placeholder="Ex: S01")

            gr.Markdown("<div class='card'><h3>📂 Upload CSV File</h3></div>")
            file = gr.File(file_types=[".csv"])

            submit_btn = gr.Button("🚀 Analyze Student Data")

        # RIGHT SIDE OUTPUTS
        with gr.Column(scale=2):
            gr.Markdown("<div class='card'><h3>📊 Weakness Summary</h3></div>")
            weakness_output = gr.Markdown("")

            gr.Markdown("<div class='card'><h3>📘 Topic Breakdown</h3></div>")
            explanation_output = gr.Markdown("")

            gr.Markdown("<div class='card'><h3>📅 Study Plan</h3></div>")
            plan_output = gr.Markdown("")

    submit_btn.click(
        process_file,
        inputs=[api_key, student_id, file],
        outputs=[weakness_output, explanation_output, plan_output]
    )

demo.launch()
