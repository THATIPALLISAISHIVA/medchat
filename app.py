import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain.chains import ConversationalRetrievalChain
from prompt import PROMPT
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="MedChat 🤖",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 18px 18px 5px 18px;
        margin: 10px 0;
        max-width: 80%;
        float: right;
        clear: both;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    
    .bot-message {
        background: white;
        color: #2d3748;
        padding: 15px 20px;
        border-radius: 18px 18px 18px 5px;
        margin: 10px 0;
        max-width: 80%;
        float: left;
        clear: both;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    
    .message-container {
        overflow: hidden;
        margin-bottom: 20px;
    }
    
    .warning-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 12px;
        margin-top: 10px;
        border-radius: 5px;
        font-size: 0.9em;
        color: #856404;
    }
    
    .title-container {
        text-align: center;
        padding: 20px 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        margin-bottom: 30px;
        color: white;
    }
    
    .emoji {
        font-size: 1.3em;
        margin-right: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Title section
st.markdown("""
<div class="title-container">
    <h1>🩺 MedChat Assistant 🤖</h1>
    <p style="font-size: 1.1em; margin-top: 10px;">AI-Powered Indian Pharmaceutical Information System</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize models and vector store with caching
@st.cache_resource
def load_models():
    """Load and cache the embeddings, vector store, and LLM"""
    try:
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        db = FAISS.load_local(
            "vectorstore", 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        
        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0.2,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
        
        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=db.as_retriever(search_kwargs={"k": 4}),
            combine_docs_chain_kwargs={"prompt": PROMPT},
            return_source_documents=False
        )
        
        return qa_chain
    except Exception as e:
        st.error(f"Error loading models: {str(e)}")
        return None

# Load the QA chain
qa_chain = load_models()

# Display chat history
chat_container = st.container()
with chat_container:
    for i, message in enumerate(st.session_state.messages):
        if message["role"] == "user":
            st.markdown(f"""
            <div class="message-container">
                <div class="user-message">
                    <span class="emoji">👤</span> {message["content"]}
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="message-container">
                <div class="bot-message">
                    <span class="emoji">🤖</span> {message["content"]}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if i == len(st.session_state.messages) - 1 or (i < len(st.session_state.messages) - 1 and st.session_state.messages[i + 1]["role"] == "user"):
                st.markdown("""
                <div class="warning-box">
                    ⚠️ <strong>Medical Disclaimer:</strong> Information provided may be inaccurate or incomplete. 
                    Always consult a qualified healthcare professional for accurate medical advice and diagnosis.
                </div>
                """, unsafe_allow_html=True)

# Sidebar with information
with st.sidebar:
    st.markdown("### 📋 About MedChat")
    st.info("""
    MedChat is an AI-powered assistant that provides information about:
    - 💊 Medicine names and compositions
    - 📝 Dosage recommendations
    - ⚕️ Usage instructions
    - ⚠️ Side effects and precautions
    """)
    
    st.markdown("### ⚡ Features")
    st.success("""
    - Context-aware conversations
    - Indian pharmaceutical database
    - Quick and accurate responses
    """)
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.rerun()
    
    st.markdown("---")
    st.caption("🔒 Your privacy matters. Conversations are not stored permanently.")

# Chat input
query = st.chat_input("💬 Ask about medicines, dosage, usage, side effects...")

# Process user input
if query and qa_chain:
    st.session_state.messages.append({"role": "user", "content": query})
    
    with st.spinner("🤖 Consulting medical knowledge base..."):
        try:
            result = qa_chain.invoke({
                "question": query,
                "chat_history": st.session_state.chat_history
            })
            
            answer = result.get("answer") or result.get("result", "I apologize, but I couldn't generate a response. Please try again.")
            
            st.session_state.chat_history.append((query, answer))
            st.session_state.messages.append({"role": "assistant", "content": answer})
            
            st.rerun()
            
        except Exception as e:
            error_msg = f"An error occurred while processing your request: {str(e)}"
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
            st.error(error_msg)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #718096; padding: 20px;">
    <p>Made with ❤️ for better healthcare information access</p>
    <p style="font-size: 0.9em;">Powered by Groq AI • LangChain • FAISS</p>
</div>
""", unsafe_allow_html=True)
