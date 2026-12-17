from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re
import nltk

nltk.download('stopwords') # stop words
nltk.download('vader_lexicon') # Lexicon for VADER Model
nltk.download('wordnet') # vocablury for lemmatization
nltk.download('punkt') # Tokenizer Rules
nltk.download('punkt_tab')

stop_words= set(stopwords.words('english'))
lemmatizer= WordNetLemmatizer()

def preprocess(text):
    # Convert review into Lowercase form
    text= text.lower()

    # Remove puncuations, numbers
    text= re.sub(r"[^a-z\s]","",text)

    # Tokenize the review: convert sentence into words
    tokens= word_tokenize(text)

    # Remove stop words
    stop_words= set(stopwords.words('english'))
    important_words={'not','no','nor'}
    stop_words= stop_words - important_words
    tokens= [token for token in tokens if token not in stop_words]

    # Lemmatization
    tokens= [lemmatizer.lemmatize(token) for token in tokens]

    # join tokens back to string
    return " ".join(tokens)

if __name__ == "__main__":
    review="The product was not good and broken!!!"
    print(preprocess(review))