import json
import gradio as gr

from app.ingestion import DocumentLoader
from app.preprocessing import clean_text, chunk_text
from app.pipelines import summarize, run_ner, answer_question, semantic_similarity
from app.utils import safe_execute


def format_qa_result(qa):
    if isinstance(qa, dict):
        if "error" in qa:
            return qa["error"]
        return qa.get("answer", str(qa))
    return str(qa)


def format_similarity(scores, chunks):
    ranked = sorted(zip(scores, chunks), key=lambda x: x[0], reverse=True)[:3]

    output = []
    for score, chunk in ranked:
        snippet = chunk[:200].strip()
        output.append(f"Score: {score:.3f}\n{snippet}...\n")

    return "\n".join(output)


def process_file(file, question, similarity_query):
    if file is None:
        return "No file uploaded.", "", "", ""

    try:
        text = DocumentLoader.load(file.name)

        if not text.strip():
            return "Empty file.", "", "", ""

        text = clean_text(text)
        chunks = chunk_text(text)

        summary = safe_execute(summarize, chunks)
        ner = safe_execute(run_ner, text[:2000])
        qa = safe_execute(answer_question, question, text[:3000]) if question else "No question provided."
        sim = safe_execute(semantic_similarity, similarity_query, chunks) if similarity_query else []

        return (
            str(summary),
            json.dumps(ner, indent=2),
            format_qa_result(qa),
            format_similarity(sim, chunks),
        )

    except Exception as e:
        return f"Error: {str(e)}", "", "", ""


def build_ui():
    with gr.Blocks() as demo:
        gr.Markdown("# AI Document Insight System")

        file_input = gr.File(label="Upload Document")
        question_input = gr.Textbox(label="Ask a Question")
        sim_input = gr.Textbox(label="Semantic Search Query")

        btn = gr.Button("Process")

        summary_output = gr.Textbox(label="Summary", lines=6)
        ner_output = gr.Code(label="NER", language="json")
        qa_output = gr.Textbox(label="Answer", lines=3)
        sim_output = gr.Textbox(label="Top Semantic Matches", lines=8)

        btn.click(
            process_file,
            inputs=[file_input, question_input, sim_input],
            outputs=[summary_output, ner_output, qa_output, sim_output],
        )

    return demo