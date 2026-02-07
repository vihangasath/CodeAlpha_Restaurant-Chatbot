import pickle
import json
import random
import numpy as np
from tensorflow.keras.models import load_model
from src.utils import bow

class Brain:
    def __init__(self, model_path, data_path, intents_path):
        # Load Model and Data
        self.model = load_model(model_path)
        self.data = pickle.load(open(data_path, "rb"))
        self.words = self.data['words']
        self.classes = self.data['classes']
        
        with open(intents_path, 'r') as file:
            self.intents = json.load(file)

    def predict(self, sentence):
        """Returns the intent of the sentence."""
        p = bow(sentence, self.words, show_details=False)
        res = self.model.predict(np.array([p]))[0]
        ERROR_THRESHOLD = 0.25
        
        results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
        results.sort(key=lambda x: x[1], reverse=True)
        
        return_list = []
        for r in results:
            return_list.append({"intent": self.classes[r[0]], "probability": str(r[1])})
        return return_list

    def get_response(self, ints):
        """Returns a random response for the intent."""
        if not ints:
            return "I'm not sure what you mean."
            
        tag = ints[0]['intent']
        list_of_intents = self.intents['intents']
        
        for i in list_of_intents:
            if i['tag'] == tag:
                return random.choice(i['responses'])
        return "I don't understand."