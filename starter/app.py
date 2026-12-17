"""One screen, one answer. Run with: streamlit run app.py"""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

OUT = Path(__file__).parent / "out"
st.set_page_config(page_title="Bikes needed today", page_icon="🚲")

if not (OUT / "answer.csv").exists():
    st.title("Bikes needed today, by station")
    st.info("There is no answer yet. The first one appears after refresh.py has run.")
    st.stop()

answer = pd.read_csv(OUT / "answer.csv", dtype={"station": str})
status = json.loads((OUT / "status.json").read_text(encoding="utf-8"))
day = answer["answer_for"].iloc[0]

st.title("Bikes needed today, by station")

if status["ok"]:
    st.caption(f"For {day}. Average of the last three days. Updated {status['ran_at'].replace('T', ' at ')}.")
else:
    st.warning(f"Today's numbers are not ready. {' '.join(status['problems'])} This is the answer for {day}.")

for row in answer.itertuples():
    st.metric(row.name, row.bikes)
st.caption("Something looks wrong? Tell the person who looks after this page, and say which station.")
