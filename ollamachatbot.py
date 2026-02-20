#import required libraries 
import os
import streamlit as st

#import ollama LLM from langChain community package
from langchain_community.llms import Ollama 

#import Prompt Template to structure input 
from langchain_core.prompts import ChatPromptTemplate

#import Output Parser to convert model output into string
from langchain_core.output_parsers import StrOutputParser

#-------------------------
#Step 1 - Create Prompt Template 
#-------------------------

prompt = ChatPromptTemplate.from_messages(
[
    ("system","You are helpful assistant. Please respond clearly to the question asked."),
     
     ("user","Question:{question}")
]
)

#-------------------------
#Step 2 - Streamlit App UI
#-------------------------

#APP TITLE
st.title("langChain Demo with Gemma Model(ollama)")

#Text input bnox for user question
input_text = st.text_input("What question do you have in mind?")

#-------------------------
#Step 3 - Load Ollama Model
#--------------------------

#Load local Gemma Model 
llm = Ollama(model="gemma2:2b") 

#Convert model output to string
output_parser = StrOutputParser()

#Create LangChain pipeline(Prompt -> Model -> Output Parser)
chain = prompt | llm | output_parser

#------------------
#Step 4 - Rund Model When User Input Question
#--------------------------------------------

if input_text:
    response = chain.invoke({"question":input_text})
    st.write(response)

