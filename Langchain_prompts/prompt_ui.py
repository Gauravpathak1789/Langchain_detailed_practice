#this is the dynamic single turn conversation using the prompt template with the model using the langchain_core.prompts module
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
import streamlit as st
load_dotenv()
import os

model=ChatGoogleGenerativeAI(model="gemini-3.7-flash", google_api_key=os.environ.get('GOOGLE_API_KEY'))

st.header("Research tool")

paper_input=st.selectbox("Select research paper name:",["Attention is all you need","BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding","GPT-3: Language Models are Few-Shot Learners"])

style_input=st.selectbox("Select Explanation style:",["Beginner-friendly","Intermediate","Advanced","code-oriented","Mathematical","Theoretical"])

length_input=st.selectbox("Select Explanation length:",["Short","Medium","Long"])

template=load_prompt("template.json")

#fill the placeholders





if st.button("Summarize"):
    chain=template|model
    result=chain.invoke({"paper_input": paper_input, "style_input": style_input, "length_input": length_input})
    st.write(result.text)