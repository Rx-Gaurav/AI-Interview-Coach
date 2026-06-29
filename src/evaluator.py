from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
model=SentenceTransformer('all-MiniLM-L6-v2')
def evaluate_answer( ideal_answer,candidate_answer):  
    ideal_embedding=model.encode([ideal_answer])
    candidate_embedding=model.encode([candidate_answer])
    similarity=cosine_similarity(ideal_embedding,candidate_embedding)[0][0]
    score=round(similarity*100)
    if score>=90:
        feedback="Excellent! Your answer is very close to the ideal answer. Score: {score}%"
    elif score>=70:
        feedback="Good job! Your answer is fairly close to the ideal answer. Score: {score}%"    
    elif score>=50: 
        feedback="Not bad! Your answer is somewhat close to the ideal answer. Score: {score}%"
    else:
        feedback="Needs improvement. Your answer is quite different from the ideal answer. Score: {score}%"
    return{"score":score,"feedback":feedback}
