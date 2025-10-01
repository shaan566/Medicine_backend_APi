import pandas as pd

input_text = "itching,skin_rash,nodal_skin_eruptions"
symptoms = input_text.split(",")  # ["itching","skin_rash","nodal_skin_eruptions"]

# Create 0/1 features
input_dict = {feature: [1 if feature in symptoms else 0] for feature in all_features}
input_df = pd.DataFrame(input_dict)

# Predict
disease = model.predict(input_df)[0]
print(disease)
