import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from config import db

# nfc_card_id  = قارئ البوابة (ESP)
# nfc_card_id_2 = قارئ المحاضرات (USB)
students = [
    {"doc_id": "1", "nfc_card_id": "3686285164",  "nfc_card_id_2": "1816115419"},  # مازن وجيه
    {"doc_id": "2", "nfc_card_id": "3848617074",  "nfc_card_id_2": "1916560869"},  # عمر محمد
    {"doc_id": "3", "nfc_card_id": "1208064888",  "nfc_card_id_2": "2023424328"},  # مازن محمود
    {"doc_id": "4", "nfc_card_id": "1208029816",  "nfc_card_id_2": "2014445896"},  # كريم
    {"doc_id": "5", "nfc_card_id": "3680719999",  "nfc_card_id_2": "2136237019"},  # محمد عثمان
    {"doc_id": "6", "nfc_card_id": "3633861271",  "nfc_card_id_2": "2538772696"},  # محمد الورداني
    {"doc_id": "7", "nfc_card_id": "3569637528",  "nfc_card_id_2": "2555954388"},  # يوسف
]

for s in students:
    db.collection("students").document(s["doc_id"]).update({
        "nfc_card_id":   s["nfc_card_id"],
        "nfc_card_id_2": s["nfc_card_id_2"]
    })
    print(f"✅ Updated student {s['doc_id']}: gate={s['nfc_card_id']} | lecture={s['nfc_card_id_2']}")

print("\n✅ Done!")
