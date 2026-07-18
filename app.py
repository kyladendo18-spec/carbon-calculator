import streamlit as st

EMISSION_FACTORS ={
    "India":{
        "Transportation":0.14,
        "Electricity": 0.45,
        "Diet": 0.38,
        "Waste": 0.47
    }
}

st.set_page_config(layout="wide" , page_title="Personal Carbon Calculator App")

st.title("Personal Carbon Calculator App")

st.subheader("Your country")
country =st.selectbox("select",['India','Kenya'])


col1,col2=st.columns(2)

with col1:
    st.subheader("Daily commute distance(in km)")
    distance= st.slider("Distance",0.0, 100.0, key="distance_input")


    st.subheader("Monthly electricity consumption(in kwh)")
    electricity= st.slider("Electricity",0.0, 1000.0, key="electricity_input")

with col2:
    st.subheader("Waste generated per week(in kg)")
    waste= st.slider("Waste",0.0, 100.0, key="waste_input")


    st.subheader("Number of meals per day")
    meals= st.slider("Meals",0, key="meals_input") 


if distance>0:
    distance= distance * 365

if electricity>0:
    electricity= electricity * 12

if waste >0:
    waste = waste * 52

if meals >0:
    meals= meals * 365


transportation_emission= EMISSION_FACTORS[country]['Transportation']* distance
electricity_emission= EMISSION_FACTORS[country]['Electricity']* electricity
waste_emission= EMISSION_FACTORS[country]['Waste']* waste
meals_emission= EMISSION_FACTORS[country]['Diet']* meals

transportation_emission= round(transportation_emission/1000,2)
electricity_emission= round(electricity_emission/1000,2)
waste_emission= round(waste_emission/1000,2)
meals_emission= round(meals_emission/1000,2)


total_emission=(transportation_emission +electricity_emission+waste_emission+meals_emission,2
                )


if st.button('Display C02 emitions'):


    st.header("Results")

    col3,col4 = st.columns(2)

    with col3:
        st.subheader("Carbon Emission by Categories")
        st.info(f"Transportation: {transportation_emission} tones CO2 per year")
        st.info(f"Electricity: {electricity_emission} tones CO2 per year")
        st.info(f"Waste: {waste_emission} tones CO2 per year")
        st.info(f"Meals: {meals_emission} tones CO2 per year")

    with col4:
        st.subheader("Total Carbon Footprint")
        st.info(f"Your total carbon emission is: {total_emission} tones CO2 per year")
        st.warning("Pass")
