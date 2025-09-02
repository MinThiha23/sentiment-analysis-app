# Sentiment Analysis Web Application

A modern, user-friendly web application for analyzing sentiment in text using both VADER (Valence Aware Dictionary and sEntiment Reasoner) and machine learning models.

## Features

- **Single Text Analysis**: Analyze individual pieces of text for sentiment
- **Batch Analysis**: Process multiple texts at once
- **Dual Analysis Methods**: 
  - VADER sentiment analysis (rule-based)
  - Machine learning model analysis (if trained models are available)
- **Modern UI**: Beautiful, responsive web interface with Bootstrap 5
- **Real-time Results**: Instant sentiment analysis with confidence scores
- **Demo Mode**: Try the app with sample texts

## Screenshots

The app features a clean, modern interface with:
- Gradient background design
- Tabbed navigation
- Interactive sentiment cards
- Confidence bars and statistics
- Responsive design for all devices

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the files** to your local machine

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Single Text Analysis
1. Go to the "Single Text" tab
2. Enter or paste your text in the text area
3. Click "Analyze Sentiment"
4. View detailed results including:
   - Sentiment classification (Positive/Negative/Neutral)
   - Confidence scores
   - VADER analysis breakdown
   - ML model results (if available)

### Batch Analysis
1. Go to the "Batch Analysis" tab
2. Enter multiple texts, one per line
3. Click "Analyze All"
4. View results for all texts at once

### Demo Mode
1. Go to the "Demo" tab
2. Click on any sample text to automatically analyze it
3. Great for testing and understanding how the app works

## Technical Details

### Backend (Flask)
- **Flask**: Web framework for the API
- **NLTK**: Natural language processing toolkit
- **VADER**: Sentiment analysis using lexicon and rule-based approach
- **scikit-learn**: Machine learning capabilities (if models are available)

### Frontend
- **Bootstrap 5**: Modern CSS framework
- **Font Awesome**: Icons
- **Vanilla JavaScript**: No heavy frameworks
- **Responsive Design**: Works on all device sizes

### Sentiment Analysis Methods

#### VADER Analysis
- **Positive**: Compound score > 0.05
- **Negative**: Compound score < -0.05
- **Neutral**: Compound score between -0.05 and 0.05

#### Machine Learning Analysis
- Uses trained SVM model (if available)
- Provides confidence scores and probabilities
- Requires pre-trained models and vectorizer

## API Endpoints

- `GET /`: Main application interface
- `POST /analyze`: Analyze single text
- `POST /batch_analyze`: Analyze multiple texts
- `GET /demo`: Demo page with sample texts

## Customization

### Adding New Sentiment Categories
Modify the `analyze_sentiment_vader` function in `app.py` to add custom sentiment thresholds.

### Training New ML Models
1. Use your original sentiment analysis script to train models
2. Save models using `joblib.dump()`
3. Update the model loading paths in the app

### Styling
Modify the CSS in `templates/index.html` to customize colors, fonts, and layout.

## Troubleshooting

### Common Issues

1. **Port already in use**:
   - Change the port in `app.py`: `app.run(port=5001)`

2. **NLTK data not found**:
   - The app automatically downloads required NLTK data
   - Check internet connection for first run

3. **ML models not working**:
   - Ensure trained models exist in the same directory
   - Check file paths in the code

### Error Messages
- **"Analysis failed"**: Check the console for detailed error logs
- **"Please provide some text"**: Ensure text input is not empty
- **"ML model error"**: ML models may not be available or properly loaded

## Performance

- **VADER Analysis**: Near-instant results
- **ML Analysis**: Depends on model complexity
- **Batch Processing**: Processes multiple texts efficiently
- **Memory Usage**: Minimal for typical text analysis

## Security Considerations

- Input validation and sanitization
- No persistent storage of user data
- API rate limiting (can be added if needed)
- HTTPS recommended for production use

## Future Enhancements

- User authentication and history
- Export results to CSV/PDF
- Real-time sentiment monitoring
- Integration with social media APIs
- Advanced text preprocessing options
- Sentiment trend analysis over time

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## License

This project is open source and available under the MIT License.

## Support

For questions or support, please check the troubleshooting section or create an issue in the project repository.
