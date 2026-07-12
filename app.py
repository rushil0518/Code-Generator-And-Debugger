import streamlit as st

from graph import graph

st.set_page_config(page_title="CodePilot AI", page_icon="🤖")

st.title("🤖 CodePilot AI")

generate_tab, debug_tab = st.tabs(
    [
        "Generate",
        "Debug",
    ]
)

#Generate tab
with generate_tab :

    language = st.selectbox(
        "Programming Language",
        ["Python", "C++"]
)

    prompt = st.text_area("Enter your coding task")

    explain = st.checkbox("Explain Generated Code")

    if st.button("Generate Code"):

        if prompt.strip():

            state = {
            "prompt": prompt,
            "language": language,
            "code": "",
            "fixed_code": "",
            "stdout": "",
            "stderr": "",
            "execution_status": "",
            "explanation": "",
            "retries": 0,
            "explain": explain,
            "mode": "generate",
            }

            result = graph.invoke(state)
            print(result)

            st.subheader("Generated Code")
            st.code(result["code"], language.lower())

            st.subheader("Explanation")
            st.write(result["explanation"])

#Debug tab

with debug_tab:

    language = st.selectbox(
        "Programming Language",
        ["Python", "C++"],
        key="debug_language",
    )

    code = st.text_area(
        "Paste your code",
        height=300,
    )

    if st.button(
        "Debug Code"
    ):
        if code.strip():
            state = {
                "prompt": "",
                "language": language,
                "code": code,
                "fixed_code": "",
                "stdout": "",
                "stderr": "",
                "execution_status": "",
                "explanation": "",
                "retries": 0,
                "explain": False,
                "mode": "debug",
            }

            result = graph.invoke(state)

            if result["execution_status"] == "SUCCESS":

                st.success("Code executed successfully.")

                if result["stdout"]:
                    st.subheader("Output")
                    st.code(result["stdout"])
            
            else:

                st.error("Execution failed.")

                st.subheader("Error")
                st.code(result["stderr"])

                st.subheader("Fixed Code")
                st.code(result["fixed_code"], language.lower())
                
            