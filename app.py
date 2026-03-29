import gradio as gr
from budget_ai import analyze_budget

def budget_app(income, rent, food, travel, other):
    result = analyze_budget(income, rent, food, travel, other)
    return result

interface = gr.Interface(
    fn=budget_app,
    inputs=[
        gr.Number(label="Monthly Income"),
        gr.Number(label="Rent"),
        gr.Number(label="Food"),
        gr.Number(label="Travel"),
        gr.Number(label="Other Expenses"),
    ],
    outputs="text",
    title="AI Budget Advisor",
    description="Get smart financial advice using AI"
)

interface.launch()