#import nltk
from textblob import TextBlob

    
#text = "Textblob is a useful tool for NLP tasks."
blob = TextBlob("Textblob is a useful tool for NLP tasks.")
print(blob.sentiment)