import streamlit as st
from ultralytics import YOLO
from PIL import Image
import pandas as pd
import matplotlib.pyplot as plt
import requests
from report import create_report

st.set_page_config(page_title="Concrete AI",layout="wide")

st.title("Concrete AI Inspection Platform")

input_method=st.sidebar.radio(
"Input Method",
["Upload Image","Camera"]
)

image=None

if input_method=="Upload Image":

    file=st.sidebar.file_uploader(
    "Upload image",
    type=["jpg","png","jpeg"]
    )

    if file:
        image=Image.open(file)

if input_method=="Camera":

    cam=st.camera_input("Take Photo")

    if cam:
        image=Image.open(cam)

@st.cache_resource
def load_model():

    return YOLO("yolov8n.pt")

model=load_model()

if image:

    col1,col2=st.columns(2)

    with col1:
        st.image(image,use_container_width=True)

    results=model(image)

    annotated=results[0].plot()

    with col2:
        st.image(annotated,use_container_width=True)

    defects=[]

    for box in results[0].boxes:

        cls=int(box.cls[0])
        conf=float(box.conf[0])
        label=model.names[cls]

        defects.append({
        "defect":label,
        "confidence":round(conf,2)
        })

    if defects:

        df=pd.DataFrame(defects)

        crack=(df["defect"]=="crack").sum()
        spalling=(df["defect"]=="spalling").sum()

        total=len(df)

        risk=crack*0.4+spalling*0.6

        m1,m2,m3,m4=st.columns(4)

        m1.metric("Total",total)
        m2.metric("Crack",crack)
        m3.metric("Spalling",spalling)
        m4.metric("Risk",risk)

        st.dataframe(df)

        fig,ax=plt.subplots()

        df["defect"].value_counts().plot(kind="bar",ax=ax)

        st.pyplot(fig)

        if st.button("Generate Report"):

            report=create_report(total,crack,spalling,risk)

            st.success("Report created")

            with open(report,"rb") as f:

                st.download_button(
                "Download Report",
                f,
                "inspection_report.pdf"
                )

        # send to n8n

        try:

            requests.post(
            "http://localhost:5678/webhook/concrete",
            json={
            "total":total,
            "crack":crack,
            "spalling":spalling,
            "risk":risk
            }
            )

        except:

            pass