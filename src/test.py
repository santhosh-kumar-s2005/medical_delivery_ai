from predict import predict_priority

def show_result(test_name, input_data, result):
    print(f"\n🧪 {test_name}")
    print("--------------------------------------------------")
    print(f"Package Type       : {input_data['Package_Type']}")
    print(f"Product            : {input_data['Product']}")
    print(f"Essentiality Level : {input_data['Essentiality_Level']}")
    print(f"Deadline (hrs)     : {input_data['Deadline_hrs']}")
    print(f"Distance (km)      : {input_data['Distance_km']}")
    print("--------------------------------------------------")
    print(f"Priority Group     : {result['Final_Priority']}")
    print(f"Priority Score     : {round(result['Confidence_Score'], 2)}")
    print("==================================================")


# -------------------------
# TEST CASE 1: Essential medical (Bandage)
# -------------------------
test1 = {
    "Package_Type": "Medical",
    "Product": "Gloves",
    "Essentiality_Level": "Essential",
    "Deadline_hrs": 48,
    "Distance_km": 30
}

result1 = predict_priority(test1)
show_result("TEST CASE 1 — Essential Medical", test1, result1)


# -------------------------
# TEST CASE 2: Life-saving (Oxygen Mask)
# -------------------------
test2 = {
    "Package_Type": "Medical",
    "Product": "Oxygen Mask",
    "Essentiality_Level": "Life_Saving",
    "Deadline_hrs": 6,
    "Distance_km": 20
}

result2 = predict_priority(test2)
show_result("TEST CASE 2 — Life-Saving Emergency", test2, result2)


# -------------------------
# TEST CASE 3: Non-medical
# -------------------------
test3 = {
    "Package_Type": "Food",
    "Product": "NA",
    "Essentiality_Level": "NA",
    "Deadline_hrs": 72,
    "Distance_km": 5
}

result3 = predict_priority(test3)
show_result("TEST CASE 3 — Non-Medical Delivery", test3, result3)
