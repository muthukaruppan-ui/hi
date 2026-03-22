import pickle

model = pickle.load(open('backend/model.pkl', 'rb'))

def predict_price(pages, rating):
    result = model.predict([[pages, rating]])
    return result[0]