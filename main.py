from langchain_ollama import OllamaLLM
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain


load_dotenv()

def main():
    print("Hello from langchain-course!")

    # # Create LLM
    llm = OllamaLLM(model="llama3")
    prompt = PromptTemplate.from_template("Explain {topic} simply")
    chain = LLMChain(llm=llm, prompt=prompt)
    print(chain.run(topic="LangChain"))

# --------------------demo prompt------------------------
    # # Simple prompt
#     my_info = """
# LangChain is a Python framework for building applications with language models. 
# It allows chaining prompts, agents, memory, and more.
# """
    # prompt = PromptTemplate.from_template("Explain {topic} in simple terms")
    # formatted_prompt = prompt.format(topic="LangChain")

    # Invoke model
    # response = llm.invoke(formatted_prompt)

    # print("\nResponse:")
    # print(response)
# ------------------demo prompt end----------------------
if __name__ == "__main__":
    main()