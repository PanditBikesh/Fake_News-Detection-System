import streamlit as st
import joblib

model = joblib.load("fake_news_model.pkl")

# Page Configuration
st.set_page_config(
    page_title = "Fake News Detection",
    page_icon = "📰",
    layout = "centered"
)

# App Title
st.title("Fake News Detection System")

st.markdown(
    """This application uses "Machine Learning" and "Natural Language Processing" to classify news articles as "Real News" or "Fake News" """
    
)

st.info(" For better prediction accuracy, enter complete news articles instead of short sentences.")

# User Input
news_text = st.text_area(
    "Enter News Article",
    height = 250,
    placeholder = "Paste complete news article here ..."
)

# Prediction Button
if st.button("Predict News"):
    if news_text.strip() == "":
        st.warning("⚠ Please enter news content.")
    else :
        prediction = model.predict([news_text])
        st.subheader("Prediction Result")
        
        # Real News = 1
        # Fake News = 0
        
        if prediction[0] == 1:
            st.success("This is REAL NEWS")
        else :
            st.error("This is FAKE NEWS") 
            
# Example Inputs
st.markdown("---")

st.subheader("Example News Articles")

real_example = """
NASA scientists confirmed the discovery of water molecules
on the surface of Mars during recent space missions.
"""
fake_example = """
A secret alien organization has been controlling world 
governments through hidden satellite signals for decades.
"""

st.text_area("Real News Example", real_example, height = 120)
st.text_area("Fake News Example", fake_example, height = 120)

# Footer
st.markdown(
    """
    ### Technologies Used
    - Python
    - Streamlit
    - Scikit-learn
    - TF-IDF Vectorization
    - NLP
    
    Developed as a Machine Learning Project for Fake News Detection.
    """
    
)                   

st.markdown(
    """
### Future improvements may include:
- Real-time news verification
- News API integration
- BERT transformer models
- Source credibility analysis
- Live web fact checking
- Multilingual fake news detection
"""
    
)