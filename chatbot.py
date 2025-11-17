import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Try to use a valid model
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    chat = model.start_chat(history=[])
except Exception as e:
    st.error(f"Error initializing model: {e}")
    st.stop()

# Streamlit UI
st.set_page_config(page_title="Pet cure Chatbot", page_icon="💬")
st.title("Pet cure")
st.subheader("Ask me anything about Pet's health.")

# Expanded 30 keywords for filtering
period_keywords = [
    "pet health", "well-being", "veterinary", "vet", "clinic", "checkup",
"diagnosis", "treatment", "medicine", "medication", "first aid",
"infection", "disease", "allergy", "symptoms", "conditions",
"vaccination", "immunization", "deworming", "flea", "ticks",
"parasites", "mites", "lice", "rabies", "distemper", "parvo"
"skin", "coat", "fur", "paws", "ears", "eyes", "nose", "teeth",
"gums", "tail", "claws", "nails", "stomach", "digestive system",
"respiratory", "heart", "lungs", "kidney", "liver", "joints",
"bones", "muscles"
"vomiting", "diarrhea", "coughing", "sneezing", "fever", "itching",
"hair loss", "shedding", "wounds", "injury", "pain", "swelling",
"dehydration", "obesity", "arthritis", "diabetes", "heatstroke",
"urinary infection", "ear infection", "eye infection", "skin infection"
"dog", "cat", "puppy", "kitten", "bird", "rabbit", "hamster",
"fish", "turtle", "parrot"
"diet", "nutrition", "food", "meal", "treats", "hydration",
"water intake", "supplements", "vitamins", "protein",
"homemade food", "digestive issues"
"anxiety", "stress", "aggression", "fear", "training",
"behavior issues", "lethargy", "hyperactive", "sleeping habits"
"neutering", "spaying", "pregnancy", "heat cycle", "mating",
"breeding", "lactation", "newborn care"
"bathing", "cleaning", "grooming", "nail trim", "ear cleaning",
"teeth cleaning", "hygiene"
"not eating", "not drinking", "difficulty breathing", "collapse",
"bleeding", "seizure", "choking", "poisoning", "accident",
"emergency"
"hello", "hi", "hey", "help", "query", "question", "advice",
"tips", "guidance", "support"
]
  
# Input field
user_input = st.text_input("You:", "")

def is_period_related(text):
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in period_keywords)

if user_input:
    if is_period_related(user_input):
        try:
            # Add context to keep responses focused
            prompt = f"You are a Pet health expert. Only answer about Pet health and related topics.\n\nQuestion: {user_input}"
            response = chat.send_message(prompt)
            st.markdown(f"**Pet Cure:** {response.text}")
        except Exception as e:
            st.error(f"⚠️ Error responding to your message: {e}")
    else:
        st.warning("I can only answer questions related to Pet health.")