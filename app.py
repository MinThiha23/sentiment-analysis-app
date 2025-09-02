#!/usr/bin/env python
# coding: utf-8

# In[3]:


from flask import Flask, render_template, request, jsonify
import pandas as pd
import re
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
import joblib
import os

app = Flask(__name__)

# Download required NLTK data
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

try:
    nltk.data.find('wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('stopwords')
except LookupError:
    nltk.download('stopwords')

# Initialize NLTK components
sia = SentimentIntensityAnalyzer()
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def advanced_clean_text(text):
    """Clean and preprocess text for sentiment analysis"""
    if pd.isna(text):
        return ""
    
    text = str(text)
    text = re.sub(r"http\S+|www\S+|https\S+", '', text)  # Remove URLs
    text = re.sub(r'\W', ' ', text)  # Remove non-alphanumeric characters
    text = re.sub(r'\s+', ' ', text)  # Replace multiple spaces with a single space
    text = text.strip().lower()
    text = ' '.join([lemmatizer.lemmatize(word) for word in text.split() if word not in stop_words])
    return text

def analyze_sentiment_vader(text):
    """Analyze sentiment using VADER"""
    cleaned_text = advanced_clean_text(text)
    if not cleaned_text.strip():
        return {'sentiment': 'neutral', 'confidence': 0.0, 'scores': {'pos': 0, 'neg': 0, 'neu': 0, 'compound': 0}}
    
    scores = sia.polarity_scores(cleaned_text)
    
    # Determine sentiment based on compound score
    if scores['compound'] > 0.05:
        sentiment = 'positive'
    elif scores['compound'] < -0.05:
        sentiment = 'negative'
    else:
        sentiment = 'neutral'
    
    # Calculate confidence based on compound score magnitude
    confidence = abs(scores['compound'])
    
    return {
        'sentiment': sentiment,
        'confidence': confidence,
        'scores': scores
    }

def analyze_sentiment_ml(text):
    """Analyze sentiment using machine learning model (if available)"""
    try:
        # Try to load the trained model
        if os.path.exists('svm_sentiment_model.pkl'):
            model = joblib.load('svm_sentiment_model.pkl')
            vectorizer = joblib.load('tfidf_vectorizer.pkl')
            
            cleaned_text = advanced_clean_text(text)
            if not cleaned_text.strip():
                return {'sentiment': 'neutral', 'confidence': 0.0, 'method': 'ML Model'}
            
            # Transform text using the same vectorizer
            text_vector = vectorizer.transform([cleaned_text])
            
            # Get prediction and probability
            prediction = model.predict(text_vector)[0]
            probabilities = model.predict_proba(text_vector)[0]
            
            # Get confidence (highest probability)
            confidence = max(probabilities)
            
            return {
                'sentiment': prediction,
                'confidence': confidence,
                'method': 'ML Model',
                'probabilities': {
                    'positive': probabilities[0] if len(probabilities) >= 3 else 0,
                    'neutral': probabilities[1] if len(probabilities) >= 3 else 0,
                    'negative': probabilities[2] if len(probabilities) >= 3 else 0
                }
            }
        else:
            return None
    except Exception as e:
        print(f"ML model error: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'Please provide some text to analyze'}), 400
        
        # Analyze using VADER
        vader_result = analyze_sentiment_vader(text)
        
        # Try ML model analysis
        ml_result = analyze_sentiment_ml(text)
        
        # Combine results
        result = {
            'text': text,
            'vader_analysis': vader_result,
            'ml_analysis': ml_result,
            'timestamp': pd.Timestamp.now().isoformat()
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/batch_analyze', methods=['POST'])
def batch_analyze():
    try:
        data = request.get_json()
        texts = data.get('texts', [])
        
        if not texts or not isinstance(texts, list):
            return jsonify({'error': 'Please provide a list of texts to analyze'}), 400
        
        results = []
        for text in texts:
            if text.strip():
                vader_result = analyze_sentiment_vader(text)
                ml_result = analyze_sentiment_ml(text)
                
                results.append({
                    'text': text,
                    'vader_analysis': vader_result,
                    'ml_analysis': ml_result
                })
        
        return jsonify({'results': results, 'total_analyzed': len(results)})
        
    except Exception as e:
        return jsonify({'error': f'Batch analysis failed: {str(e)}'}), 500

@app.route('/demo')
def demo():
    """Demo page with sample texts"""
    sample_texts = [
        "This product is amazing! I love it so much!",
        "The service was okay, nothing special.",
        "I'm very disappointed with this purchase. It's terrible!",
        "Great experience, highly recommend!",
        "It works, but could be better.",
        "Absolutely love this! Best purchase ever!",
        "Not worth the money at all.",
        "Pretty good, satisfied with the quality."
    ]
    return render_template('demo.html', sample_texts=sample_texts)

@app.route('/health')
def health():
    """Health check endpoint for deployment monitoring"""
    return jsonify({'status': 'healthy', 'service': 'sentiment-analysis-app'})

if __name__ == '__main__':
    # Get port from environment variable (for deployment) or use default
    port = int(os.environ.get('PORT', 5000))
    
    # For production, only bind to localhost in development
    host = '0.0.0.0' if os.environ.get('FLASK_ENV') == 'production' else '127.0.0.1'
    
    app.run(debug=False, host=host, port=port)


# In[ ]:




