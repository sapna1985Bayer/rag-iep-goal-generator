from rag_pipeline import FAISSRAGPipeline

def generate_prompt(student_info, assessment_results):
    return (
        f"Student profile: {student_info}\n"
        f"Assessment results: {assessment_results}\n\n"
        "You MUST structure your response exactly as follows. Do NOT add or remove sections, and respond only with the requested format:\n\n"
        "Measurable postsecondary goals:\n"
        "Employment: \"<specific employment goal>\"\n"
        "Education/Training: \"<specific education or training goal>\"\n\n"
        "Measurable annual goal aligned with standards:\n"
        "\"<annual goal description referencing skills and timeline>\"\n\n"
        "Alignment to standards:\n"
        "• Occupational Outlook Handbook standards for [relevant occupation(s)]\n"
        "• State 21st Century Skills standards\n\n"
        "Short-term objectives/benchmarks that support the annual goal:\n"
        "• <list of specific short-term objectives>\n\n"
        "Example output:\n"
        "Measurable postsecondary goals:\n"
        "Employment: \"After high school, Clarence will obtain a full-time job at Walmart as a sales associate.\"\n"
        "Education/Training: \"After high school, Clarence will complete on-the-job training provided by Walmart and participate in employer workshops.\"\n\n"
        "Measurable annual goal aligned with standards:\n"
        "\"In 36 weeks, Clarence will demonstrate effective workplace communication by...\"\n\n"
        "Alignment to standards:\n"
        "• Occupational Outlook Handbook standards for Retail Sales Workers\n"
        "• State 21st Century Skills standards\n\n"
        "Short-term objectives/benchmarks that support the annual goal:\n"
        "• Participate in mock customer interactions weekly.\n"
        "• Complete training on communication skills."
    )


def get_rag_response(student_info, assessment_results, llm, k=5):
    rag = FAISSRAGPipeline()
    query = generate_prompt(student_info, assessment_results)
    relevant_docs = rag.retrieve(query, k=k)
    full_context = "\n".join(relevant_docs) + "\n" + query
    response = llm(full_context)
    return response

