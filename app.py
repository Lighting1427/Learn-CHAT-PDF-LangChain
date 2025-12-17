import streamlit as st
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings 
from langchain_community.chat_models import ChatOllama 
from langchain_community.vectorstores import FAISS

from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
from langchain.prompts import PromptTemplate

from htmlTemplates import css, bot_template, user_template

def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text += page.extract_text()
    return text

def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, 
        chunk_overlap=100,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks

def get_vectorstore(text_chunks):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    vectorstore = FAISS.from_texts(texts=text_chunks, embedding=embeddings)
    return vectorstore

def get_conversation_chain(vectorstore):
    llm = ChatOllama(model="qwen2.5:7b", temperature=0.3)

    memory = ConversationBufferMemory(
        memory_key='chat_history', 
        return_messages=True,
        output_key='answer'
    )
    
    custom_template = """คุณเป็นผู้ช่วยฝ่ายบุคคล (HR) ที่ฉลาดและเป็นมิตร หน้าที่ของคุณคือตอบคำถามพนักงานโดยใช้ข้อมูลจาก "Context" ที่ให้มาเท่านั้น
    
    กฎในการตอบ:
    1. ถ้าผู้ถามระบุระยะเวลาทำงาน ให้เปรียบเทียบกับกฎระเบียบในเอกสาร (เช่น เปรียบเทียบ 2 เดือน กับ 119 วัน)
    2. ถ้าในเอกสารระบุเงื่อนไข "ผ่านโปร" หรือ "119 วัน" ให้ถือว่าผู้ที่ทำงานน้อยกว่านั้น "ยังไม่ได้รับสิทธิ์"
    3. ตอบเป็นภาษาไทย ให้กระชับ เข้าใจง่าย
    4. ถ้าไม่พบข้อมูลในเอกสาร ให้บอกตรงๆ ว่า "ไม่มีระบุในเอกสาร" อย่าแต่งเรื่องเอง

    Context: {context}
    Chat History: {chat_history}
    Question: {question}

    Answer:"""

    QA_PROMPT = PromptTemplate(
        template=custom_template,
        input_variables=["context", "chat_history", "question"]
    )

    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
        memory=memory,
        combine_docs_chain_kwargs={"prompt": QA_PROMPT}
    )
    return conversation_chain

def handle_userinput(user_question):
    if st.session_state.conversation:
        response = st.session_state.conversation({'question': user_question})
        st.session_state.chat_history = response['chat_history']

        for i, message in enumerate(st.session_state.chat_history):
            if i % 2 == 0:
                st.write(user_template.replace(
                    "{{MSG}}", message.content), unsafe_allow_html=True)
            else:
                st.write(bot_template.replace(
                    "{{MSG}}", message.content), unsafe_allow_html=True)

def main():
    load_dotenv()
    st.set_page_config(page_title="HR Chatbot (Smart Local)", page_icon=":books:")
    st.write(css, unsafe_allow_html=True)

    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = None

    st.header("HR Chatbot :books: (Qwen 2.5 - 7B)")
    user_question = st.text_input("ถามคำถามเกี่ยวกับระเบียบการทำงาน:")
    if user_question:
        handle_userinput(user_question)

    with st.sidebar:
        st.subheader("เอกสาร HR")
        pdf_docs = st.file_uploader(
            "อัปโหลด PDF คู่มือพนักงาน", accept_multiple_files=True)
        
        if st.button("Process"):
            with st.spinner("กำลังอ่านเอกสาร..."):
                raw_text = get_pdf_text(pdf_docs)
                text_chunks = get_text_chunks(raw_text)
                vectorstore = get_vectorstore(text_chunks)
                st.session_state.conversation = get_conversation_chain(vectorstore)
                st.success("พร้อมใช้งานแล้ว!")

if __name__ == '__main__':
    main()