import json
import requests

def emotion_detector(text_to_analyze):
    """
    Analyzes text using Watson NLP Emotion Predict API, parses the response,
    and returns a structured dictionary including the dominant emotion.
    """
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }
    
    response = requests.post(url, json=myobj, headers=headers, timeout=10)
    
    # 1. Convert the response text into a dictionary
    formatted_response = json.loads(response.text)
    
    # 2. Extract the required set of emotions and their scores
    emotion_predictions = formatted_response['emotionPredictions'][0]['emotion']
    
    emotions_dict = {
        'anger': emotion_predictions['anger'],
        'disgust': emotion_predictions['disgust'],
        'fear': emotion_predictions['fear'],
        'joy': emotion_predictions['joy'],
        'sadness': emotion_predictions['sadness']
    }
    
    # 3. Code logic to find the dominant emotion (highest score)
    dominant_emotion = max(emotions_dict, key=emotions_dict.get)
    
    # 4. Modify the output to match the required customer format
    emotions_dict['dominant_emotion'] = dominant_emotion
    
    return emotions_dict



