# Study Assistant

Finds the topics a student is weakest in from their practice data and generates a personalized 5-day study plan.

**Live demo:** [huggingface.co/spaces/Arko3910/Study_Assistant](https://huggingface.co/spaces/Arko3910/Study_Assistant)

## How it works

1. **Upload** a CSV of question attempts and enter a student ID.
2. **Score** each topic:

   ```
   weakness_score = (1 − accuracy) × average_difficulty_weight     # Easy = 1, Medium = 2, Hard = 3
   ```

   Topics are ranked from weakest to strongest, with accuracy, average time and difficulty shown for each.
3. **Plan:** the weakest topic is sent to Llama 3.1 8B (Groq), which returns a 5-day plan with a goal, tasks, practice and a success metric for each day.

## Data format

| student_id | topic | difficulty | correct | time_taken |
|---|---|---|---|---|
| S01 | Algebra | Medium | 0 | 35 |
| S01 | Geometry | Easy | 1 | 18 |

`data_generator.py` creates a realistic synthetic dataset (`student_data.csv` is included).

## Tech stack

Pandas · NumPy · Groq (Llama 3.1 8B Instant) · Gradio

## Run locally

```bash
git clone https://github.com/Arko3910/study-assistant.git
cd study-assistant
pip install -r requirements.txt
python app.py   # enter your Groq API key in the interface
```

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Weakness scoring, plan generation, Gradio interface |
| `data_generator.py` | Synthetic attempt data |
| `study_assistant.ipynb` | Exploration and model development |
| `report.md` | Methodology write-up |

## Roadmap

- Include time taken in the weakness score
- Multi-student class dashboard
- Spaced-repetition scheduling

## Author

Built by [Asifuzzaman Arko](https://github.com/Arko3910)
