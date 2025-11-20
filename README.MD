IEP Goal Generator (RAG Pipeline)
This project generates Individualized Education Program (IEP) goals for students using a Retrieval-Augmented Generation (RAG) pipeline combined with OpenAI's language models. The system leverages relevant documents retrieved via FAISS and generates structured, standards-aligned IEP goals.

Features
Retrieval of relevant documents using FAISS

Generation of SMART and standards-aligned IEP goals

Streamlit user interface for easy input and interactive results

Local development support with SSL verification skipping

Prerequisites
Docker (for containerized deployment)

Python 3.11+ (if running locally without Docker)

OpenAI API key

Setup Instructions
1. Clone repository
bash
git clone https://github.com/your-username/iep-goal-generator.git
cd iep-goal-generator
2. Add your OpenAI API key
Create a .env file in the project root with the following content:

text
OPENAI_API_KEY=your_actual_api_key_here
3. Prepare dependencies
The project uses requirements.txt with the necessary Python packages.

4. Build Docker image (recommended)
bash
docker build -t rag-iep-goal-generator .
Running the Application
Run with Docker
bash
docker run --rm -p 8501:8501 --env-file .env rag-iep-goal-generator
Open your browser at http://localhost:8501 to access the Streamlit app.

Run Locally (without Docker)
Ensure dependencies are installed:

bash
pip install -r requirements.txt
Run Streamlit directly:

bash
streamlit run app.py
Make sure .env is loaded or set your environment variable OPENAI_API_KEY appropriately.

Using the Application
Enter detailed Student Info including age, grade, interests, etc.

Enter Assessment Results / Vision information.

Click Generate IEP Goals.

The generated output will be structured into measurable postsecondary goals, annual goals aligned with standards, alignment to occupational and state standards, and short-term objectives.

The system uses a RAG pipeline for retrieval and OpenAI for generation, with SSL verification skipping enabled for local development convenience.

Development Notes
The prompt in rag_pipeline.py is carefully crafted to enforce output formatting.

SSL verification is skipped in the Python OpenAI client for local usage.

Adjust the number of retrieved documents k in get_rag_response as needed for context relevance.

For production deployment, remove SSL verification skipping and secure your API keys.

Troubleshooting
If output formatting is inconsistent, try increasing max_tokens and lowering temperature in the LLM call.

If retrieval results seem irrelevant, check FAISS index integrity and document corpus quality.

Docker port conflicts may require changing the host port (e.g., -p 8502:8501).

Ensure .env file is correctly loaded with the OpenAI API key.