from fastapi import FastAPI
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain
import os

# Run locally: export GOOGLE_API_KEY="your_api_key"

app = FastAPI()

# Define LLM
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# Step 1: Summarize
summarize_prompt = PromptTemplate(
    input_variables=["text"],
    template="Summarize this text in 2 sentences:\n{text}"
)
summarize_chain = LLMChain(llm=llm, prompt=summarize_prompt)

# Step 2: Translate
translate_prompt = PromptTemplate(
    input_variables=["summary"],
    template="Translate the following summary into Hindi:\n{summary}"
)
translate_chain = LLMChain(llm=llm, prompt=translate_prompt)

# Sequential chain
full_chain = SimpleSequentialChain(chains=[summarize_chain, translate_chain])

class Request(BaseModel):
    text: str

@app.post("/process")
def process_text(request: Request):
    result = full_chain.run(request.text)
    return {"result": result}
