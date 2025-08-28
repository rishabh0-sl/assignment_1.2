import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain
import os

# Make sure to set GOOGLE_API_KEY in Lambda environment variables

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

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        user_text = body.get("text", "")
        
        result = full_chain.run(user_text)

        return {
            "statusCode": 200,
            "body": json.dumps({"result": result})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
