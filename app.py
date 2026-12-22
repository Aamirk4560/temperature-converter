import streamlit as st

from converter import UNITS, convert

DEFAULTS = {"Celsius": 0.0, "Fahrenheit": 32.0, "Kelvin": 273.15}

st.set_page_config(page_title="Temperature Converter", page_icon="🌡️")
st.title("🌡️ Temperature Converter")

source = st.radio("Convert from", list(UNITS), horizontal=True)
value = st.number_input(
    f"Temperature in {source} ({UNITS[source]})",
    value=DEFAULTS[source],
    step=0.1,
    format="%.2f",
    key=f"value_{source}",
)

targets = [unit for unit in UNITS if unit != source]
try:
    results = {unit: convert(value, source, unit) for unit in targets}
except ValueError as error:
    st.error(str(error))
else:
    for column, unit in zip(st.columns(len(targets)), targets):
        column.metric(unit, f"{results[unit]:.2f} {UNITS[unit]}")

st.divider()
st.caption("Made by Aamir Ali")
