# Streamlit is an open source app framework for Machine Learning and Data Science teams. Create beautiful web apps in minutes. All in pure Python.

# Study Break timer (Pomodoro Timer) using Streamlit

# pip install streamlit

import streamlit as st
import time
import winsound

def beep(frequency, duration):
    winsound.Beep(frequency, duration)

st.title("Study Break Timer Alarm")
study_time = st.number_input("Enter study time in minutes:", min_value=1, value=1)
break_time = st.number_input("Enter break time in minutes:", min_value=1, value=1)
cycles = st.number_input("Enter number of cycles:", min_value=1, value=1)

def countdown(t, phase):
    placeholder = st.empty()

    while t:
        min, secs = divmod(t, 60)
        timeformat = '{:02d}:{:02d}'.format(min, secs)
        placeholder.text(f'###{phase} ⏰: {timeformat}')

        if t == 10:  # Beep when 10 seconds are left
            beep(1000, 500)  # Beep sound

        time.sleep(1)
        t -= 1

    placeholder.text(f'### {phase} Over! ⏰: 00:00')
    beep(1000, 500)  # Beep sound when time is up


def run_timer(study_time, break_time, cycles):
    for cycle in range(1, cycles + 1):
        st.success(f"Cycle {cycle}: Study for {study_time} minutes.")
        countdown(study_time * 60, "Study Time")

        st.warning("Time for a break!")
        countdown(break_time * 60, "Break Time")

        st.info(f"Cycle {cycle} completed! Prepare for the next cycle.")

        st.balloons()  # Show balloons animation after each cycle
        st.success("All cycles completed. Great Work!")

    st.write("All cycles completed! Time to take a longer break.")
    beep(2000, 1000)  # Final beep sound

if st.button("Start Timer"):
    run_timer(study_time, break_time, cycles)

    st.write("All cycles completed! Time to take a longer break.")
    beep(2000, 1000)  # Final beep sound