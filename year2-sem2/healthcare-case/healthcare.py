# 1. Define Cases
# Sample cases with relevant attributes for diabetes and hypertension
case_1 = {
    "patient_id": 1,
    "age": 55,
    "gender": "male",
    "symptoms": ["frequent thirst", "blurred vision"],
    "test_results": {"blood_pressure": 140, "glucose_level": 180},
    "diagnosis": "diabetes",
    "treatment": "insulin therapy"
}

case_2 = {
    "patient_id": 2,
    "age": 60,
    "gender": "female",
    "symptoms": ["headache", "dizziness"],
    "test_results": {"blood_pressure": 160, "glucose_level": 120},
    "diagnosis": "hypertension",
    "treatment": "beta blockers"
}

cases = [case_1, case_2]

# 2. Define Similarity Assessment
from scipy.spatial.distance import euclidean

def calculate_similarity(new_case, existing_case):
    # Compare blood pressure and glucose levels using Euclidean distance
    test_result_dist = euclidean(
        [new_case["test_results"]["blood_pressure"], new_case["test_results"]["glucose_level"]],
        [existing_case["test_results"]["blood_pressure"], existing_case["test_results"]["glucose_level"]]
    )
    
    # Symptom similarity: Count common symptoms
    symptom_similarity = len(set(new_case["symptoms"]).intersection(existing_case["symptoms"]))
    
    # Combine similarities (weighted approach)
    overall_similarity = (1 / (1 + test_result_dist)) + symptom_similarity
    return overall_similarity

# 3. Define Case Retrieval Mechanism
def retrieve_most_similar_case(new_case, case_base):
    most_similar_case = None
    highest_similarity = -1
    
    for case in case_base:
        similarity = calculate_similarity(new_case, case)
        if similarity > highest_similarity:
            highest_similarity = similarity
            most_similar_case = case
    
    return most_similar_case

# 4. Define Case Adaptation Strategy
def adapt_case(retrieved_case, new_case):
    adapted_case = retrieved_case.copy()
    adapted_case["patient_id"] = new_case["patient_id"]
    # Adjust treatment if new symptoms indicate additional needs
    if "frequent thirst" in new_case["symptoms"] and "insulin therapy" not in retrieved_case["treatment"]:
        adapted_case["treatment"] += ", insulin therapy"
    return adapted_case

# 5. Test with a New Case
new_case = {
    "patient_id": 3,
    "age": 56,
    "gender": "male",
    "symptoms": ["frequent thirst"],
    "test_results": {"blood_pressure": 135, "glucose_level": 175},
    "diagnosis": None,
    "treatment": None
}

# Retrieve and Adapt
similar_case = retrieve_most_similar_case(new_case, cases)
adapted_case = adapt_case(similar_case, new_case)
print("Adapted Case Recommendation:", adapted_case)
