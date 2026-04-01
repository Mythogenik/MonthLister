import streamlit as st
from dataclasses import dataclass

MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
          "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

@dataclass
class Item:
    name: str

items = [
    Item("Selen"),
    Item("Bedriye"),
    Item("Kaan"),
    Item("Kilisli"),
    Item("Ahmet Erkal"),
    Item("Ayşe"),
    Item("Ziya"),
    Item("Yüksel"),
]

num_people = len(items)
num_months = len(MONTHS)

def compute_round(round_num):
    start_idx = (round_num * num_people) % num_months
    person_shift = round_num % num_people

    block = [(start_idx + i) % num_months for i in range(num_people)]

    result = []
    for i in range(num_people):
        item = items[(i + person_shift) % num_people]
        result.append((item.name, MONTHS[block[i]]))
    return result


st.title("Aşı Kontrol Planı")

round_num = st.number_input("Round seç", min_value=0, max_value=200, value=0)

data = compute_round(round_num)

for name, month in data:
    st.write(f"{name}: {month}")